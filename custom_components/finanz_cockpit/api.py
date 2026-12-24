"""Connection between the panel and the data. Every request checks the user."""

from __future__ import annotations

from collections.abc import Awaitable, Callable
from datetime import date
from functools import wraps
from http import HTTPStatus
import json
from typing import Any

from aiohttp import web
from homeassistant.components import websocket_api
from homeassistant.components.http import KEY_HASS, KEY_HASS_USER, HomeAssistantView
from homeassistant.core import HomeAssistant, callback
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.dispatcher import async_dispatcher_connect
import probatio as vol

from .const import DOMAIN, MAX_PAGES, MAX_UPLOAD_BYTES, SIGNAL_UPDATED
from .logic import RHYTHMS
from .manager import FILE_TYPES, FinanzManager, get_manager


def _iso_date(value: Any) -> str:
    try:
        return date.fromisoformat(value).isoformat()
    except (TypeError, ValueError) as err:
        raise vol.Invalid("invalid date") from err


_TEXT = vol.All(str, vol.Strip, vol.Length(min=1, max=80))
_FREE_TEXT = vol.All(str, vol.Strip, vol.Length(max=200))
_AMOUNT = vol.All(vol.Coerce(float), vol.Range(min=0, max=10_000_000))
_SIGNED = vol.All(vol.Coerce(float), vol.Range(min=-10_000_000, max=10_000_000))
_ICON = vol.Match(r"^[a-z0-9]+:[a-z0-9-]+$")
_COLOR = vol.Match(r"^#[0-9a-fA-F]{6}$")

SCHEMAS = {
    "fixed": vol.Schema(
        {
            vol.Optional("id"): str,
            vol.Required("name"): _TEXT,
            vol.Required("kind"): vol.In(["expense", "income"]),
            vol.Required("amount"): _AMOUNT,
            vol.Required("rhythm"): vol.In(list(RHYTHMS)),
            vol.Required("month"): vol.All(vol.Coerce(int), vol.Range(min=1, max=12)),
            vol.Required("day"): vol.All(vol.Coerce(int), vol.Range(min=1, max=31)),
            vol.Optional("match", default=""): _FREE_TEXT,
        }
    ),
    "budgets": vol.Schema(
        {
            vol.Optional("id"): str,
            vol.Required("name"): _TEXT,
            vol.Optional("hint", default=""): _FREE_TEXT,
            vol.Required("amount"): _AMOUNT,
            vol.Required("icon"): _ICON,
            vol.Required("color"): _COLOR,
        }
    ),
    "receipts": vol.Schema(
        {
            vol.Optional("id"): str,
            vol.Required("store"): _TEXT,
            vol.Required("date"): _iso_date,
            vol.Required("total"): _SIGNED,
            vol.Required("items"): vol.All(
                [
                    {
                        vol.Required("name"): _TEXT,
                        vol.Required("amount"): _SIGNED,
                        vol.Required("budget"): vol.Any(None, str),
                    }
                ],
                vol.Length(max=200),
            ),
        }
    ),
}

type Handler = Callable[[FinanzManager, dict[str, Any]], Awaitable[Any]]


@callback
def async_register(hass: HomeAssistant) -> None:
    """Register all commands and views."""
    hass.http.register_view(UploadView)
    hass.http.register_view(FileView)
    websocket_api.async_register_command(hass, _subscribe)
    for command, schema, handler in COMMANDS:
        websocket_api.async_register_command(
            hass,
            f"{DOMAIN}/{command}",
            _guard(handler),
            websocket_api.BASE_COMMAND_MESSAGE_SCHEMA.extend(
                {vol.Required("type"): f"{DOMAIN}/{command}", **schema}
            ),
        )


def _guard(handler: Handler) -> websocket_api.const.WebSocketCommandHandler:
    """Check the user, run the handler and send its result."""

    @websocket_api.async_response
    @wraps(handler)
    async def run(
        hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]
    ) -> None:
        manager = _manager(hass, connection, msg)
        if manager is not None:
            connection.send_result(msg["id"], await handler(manager, msg))

    return run


def _manager(
    hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]
) -> FinanzManager | None:
    manager = get_manager(hass)
    if manager is None:
        connection.send_error(msg["id"], websocket_api.ERR_NOT_FOUND, "Finanz-Cockpit not loaded")
        return None
    if not manager.allowed(connection.user):
        connection.send_error(msg["id"], websocket_api.ERR_UNAUTHORIZED, "Not allowed")
        return None
    return manager


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/subscribe"})
@callback
def _subscribe(
    hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]
) -> None:
    """Send the data now and after every change."""
    if _manager(hass, connection, msg) is None:
        return

    @callback
    def send() -> None:
        # Ask again each time: a reload may have replaced it, or access was withdrawn.
        manager = get_manager(hass)
        if manager and manager.allowed(connection.user):
            connection.send_message(websocket_api.event_message(msg["id"], manager.snapshot()))

    connection.subscriptions[msg["id"]] = async_dispatcher_connect(hass, SIGNAL_UPDATED, send)
    connection.send_result(msg["id"])
    send()


async def _save(manager: FinanzManager, msg: dict[str, Any]) -> dict[str, str]:
    kind = msg["kind"]
    item = SCHEMAS[kind](msg["item"])
    if item.get("id") and item["id"] not in manager.data[kind]:
        raise vol.Invalid("unknown id")
    if kind == "fixed":
        return {"id": manager.save_fixed(item)}
    if kind == "budgets":
        return {"id": manager.save_budget(item)}
    return {"id": await manager.async_save_receipt(item)}


async def _delete(manager: FinanzManager, msg: dict[str, Any]) -> None:
    await manager.async_delete(msg["kind"], msg["item_id"])


async def _assign(manager: FinanzManager, msg: dict[str, Any]) -> None:
    manager.assign(msg["transaction"], msg["status"], msg["ref"], msg["learn"])


async def _paid(manager: FinanzManager, msg: dict[str, Any]) -> None:
    manager.set_paid(msg["item_id"], msg["due"], msg["paid"])


async def _dismiss(manager: FinanzManager, msg: dict[str, Any]) -> None:
    manager.dismiss(msg["key"])


async def _sync(manager: FinanzManager, _msg: dict[str, Any]) -> dict[str, int]:
    return {"added": await manager.async_sync()}


async def _scan(manager: FinanzManager, msg: dict[str, Any]) -> dict[str, Any]:
    return await manager.async_scan(msg["files"])


_KIND = {vol.Required("kind"): vol.In(list(SCHEMAS))}
COMMANDS: list[tuple[str, dict, Handler]] = [
    ("save", {**_KIND, vol.Required("item"): dict}, _save),
    ("delete", {**_KIND, vol.Required("item_id"): str}, _delete),
    (
        "assign",
        {
            vol.Required("transaction"): str,
            vol.Required("status"): vol.In(["open", "budget", "fixed", "ignored", "transfer"]),
            vol.Optional("ref", default=None): vol.Any(None, str),
            vol.Optional("learn", default=False): bool,
        },
        _assign,
    ),
    (
        "paid",
        {
            vol.Required("item_id"): str,
            vol.Required("due"): _iso_date,
            vol.Required("paid"): bool,
        },
        _paid,
    ),
    ("dismiss", {vol.Required("key"): vol.All(str, vol.Length(max=120))}, _dismiss),
    ("sync", {}, _sync),
    (
        "scan",
        {vol.Required("files"): vol.All([str], vol.Length(min=1, max=MAX_PAGES))},
        _scan,
    ),
]


class UploadView(HomeAssistantView):
    """Take one photo or PDF."""

    url = f"/api/{DOMAIN}/upload"
    name = f"api:{DOMAIN}:upload"

    async def post(self, request: web.Request) -> web.Response:
        """Store the body of the request."""
        manager = get_manager(request.app[KEY_HASS])
        if manager is None:
            return self.json_message("Not loaded", HTTPStatus.SERVICE_UNAVAILABLE)
        if not manager.allowed(request[KEY_HASS_USER]):
            return self.json_message("Not allowed", HTTPStatus.FORBIDDEN)
        content = bytearray()
        async for chunk in request.content.iter_chunked(65536):
            content += chunk
            if len(content) > MAX_UPLOAD_BYTES:
                return self.json_message("Too large", HTTPStatus.REQUEST_ENTITY_TOO_LARGE)
        try:
            name = await manager.async_store_file(bytes(content))
        except HomeAssistantError:
            return self.json_message("Wrong file", HTTPStatus.UNSUPPORTED_MEDIA_TYPE)
        return web.Response(text=json.dumps({"file": name}), content_type="application/json")


class FileView(HomeAssistantView):
    """Return a stored photo to people who may see it."""

    url = f"/api/{DOMAIN}/file/{{name}}"
    name = f"api:{DOMAIN}:file"

    async def get(self, request: web.Request, name: str) -> web.StreamResponse:
        """Send the file."""
        hass = request.app[KEY_HASS]
        manager = get_manager(hass)
        if manager is None or not manager.allowed(request[KEY_HASS_USER]):
            return self.json_message("Not allowed", HTTPStatus.FORBIDDEN)
        path = manager.file_path(name)
        if path is None or not await hass.async_add_executor_job(path.is_file):
            return self.json_message("Not found", HTTPStatus.NOT_FOUND)
        return web.FileResponse(
            path,
            headers={
                "Content-Type": FILE_TYPES[path.suffix[1:]],
                "Cache-Control": "private, no-store",
                "X-Content-Type-Options": "nosniff",
            },
        )
