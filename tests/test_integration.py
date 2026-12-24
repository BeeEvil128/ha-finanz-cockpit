"""Test the integration inside Home Assistant."""

from pathlib import Path

from homeassistant import config_entries
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError, ServiceValidationError
from homeassistant.helpers import entity_registry as er
from homeassistant.setup import async_setup_component
from homeassistant.util import dt as dt_util
import pytest
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.finanz_cockpit import logic
from custom_components.finanz_cockpit.const import DOMAIN

from .conftest import JPEG


def answer(today: str, manager) -> dict:
    return {
        "readable": True,
        "store": "REWE",
        "date": today,
        "total": 5.0,
        "items": [{"name": "Brot", "amount": 5.0, "budget": "Lebensmittel"}],
    }


async def test_flow_finds_accounts(hass: HomeAssistant, bank) -> None:
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": config_entries.SOURCE_USER}
    )
    assert result["type"] == "form"
    suggested = {
        str(k): (k.description or {}).get("suggested_value") for k in result["data_schema"].schema
    }
    assert suggested["accounts"] == [bank.sensor]
    done = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        {
            "accounts": [bank.sensor],
            "ai_transactions": False,
            "all_users": False,
            "keep_images": True,
        },
    )
    assert done["type"] == "create_entry"
    await hass.async_block_till_done()
    assert hass.data["frontend_panels"]["finanz-cockpit"].require_admin is True


async def test_sensors(hass: HomeAssistant, entry) -> None:
    states = {s.entity_id: s.state for s in hass.states.async_all("sensor")}
    assert "1234.5" in [v for k, v in states.items() if k.startswith("sensor.finanz_cockpit")]
    assert len([k for k in states if k.startswith("sensor.finanz_cockpit")]) == 5


async def test_sync_scan_and_link(
    hass, entry, bank, ai, today, hass_client, hass_ws_client
) -> None:
    manager = entry.runtime_data
    bank.rows = [
        {"date": today, "amount": -5.0, "counterparty": "REWE", "description": "", "status": "BOOK"}
    ]
    ws = await hass_ws_client(hass)
    await ws.send_json_auto_id({"type": f"{DOMAIN}/sync"})
    assert (await ws.receive_json())["result"] == {"added": 1}
    assert not ai.calls  # payments stay at home unless allowed

    client = await hass_client()
    uploaded = await (await client.post(f"/api/{DOMAIN}/upload", data=JPEG)).json()
    path = Path(hass.config.path(DOMAIN)) / uploaded["file"]
    assert path.exists()
    ai.answer = answer(today, manager)
    await ws.send_json_auto_id({"type": f"{DOMAIN}/scan", "files": [uploaded["file"]]})
    result = (await ws.receive_json())["result"]
    assert result["duplicate"] is False
    receipt = manager.data["receipts"][result["id"]]
    assert receipt["transaction"]
    summary = manager.summary()
    assert summary["budgets_spent"] == 5  # once, not twice
    assert summary["unassigned"] == 0

    got = await client.get(f"/api/{DOMAIN}/file/{uploaded['file']}")
    assert await got.read() == JPEG
    assert "no-store" in got.headers["Cache-Control"]

    # The same receipt again is not counted, and its photo does not stay behind.
    second = await (await client.post(f"/api/{DOMAIN}/upload", data=JPEG)).json()
    await ws.send_json_auto_id({"type": f"{DOMAIN}/scan", "files": [second["file"]]})
    assert (await ws.receive_json())["result"] == {"id": result["id"], "duplicate": True}
    assert not (path.parent / second["file"]).exists()

    await ws.send_json_auto_id(
        {"type": f"{DOMAIN}/delete", "kind": "receipts", "item_id": result["id"]}
    )
    assert (await ws.receive_json())["success"]
    assert not path.exists()
    assert manager.summary()["unassigned"] == 5


async def test_unreadable_photo_is_deleted(hass, entry, ai) -> None:
    manager = entry.runtime_data
    name = await manager.async_store_file(JPEG)
    ai.answer = {"readable": False}
    with pytest.raises(ServiceValidationError):
        await manager.async_scan([name])
    assert not manager.file_path(name).exists()
    assert not manager.data["receipts"]


async def test_only_admins(
    hass, entry, hass_read_only_access_token, hass_client, hass_ws_client
) -> None:
    ws = await hass_ws_client(hass, hass_read_only_access_token)
    for command in ({"type": f"{DOMAIN}/subscribe"}, {"type": f"{DOMAIN}/sync"}):
        await ws.send_json_auto_id(command)
        assert (await ws.receive_json())["error"]["code"] == "unauthorized"
    client = await hass_client(hass_read_only_access_token)
    assert (await client.post(f"/api/{DOMAIN}/upload", data=JPEG)).status == 403
    name = await entry.runtime_data.async_store_file(JPEG)
    assert (await client.get(f"/api/{DOMAIN}/file/{name}")).status == 403


async def test_no_login_no_file(hass, entry, hass_client_no_auth) -> None:
    client = await hass_client_no_auth()
    name = await entry.runtime_data.async_store_file(JPEG)
    assert (await client.get(f"/api/{DOMAIN}/file/{name}")).status == 401
    assert (await client.post(f"/api/{DOMAIN}/upload", data=JPEG)).status == 401


async def test_bad_files(hass, entry, hass_client) -> None:
    client = await hass_client()
    assert (await client.post(f"/api/{DOMAIN}/upload", data=b"<html>")).status == 415
    # Home Assistant itself already refuses the first one.
    for name in ("..%2F..%2Fsecrets.yaml", "x.jpg"):
        assert (await client.get(f"/api/{DOMAIN}/file/{name}")).status in (400, 404)


async def test_sync_limit_and_bank_error(hass, entry, bank) -> None:
    manager = entry.runtime_data
    bank.error = HomeAssistantError("bank closed")
    assert await manager.async_sync() == 0
    assert "bank closed" in manager.account_list()[0]["error"]
    bank.error = None
    await manager.async_sync()
    assert manager.account_list()[0]["error"] is None
    await manager.async_sync()
    with pytest.raises(ServiceValidationError) as err:
        await manager.async_sync()
    assert err.value.translation_key == "sync_limit"
    assert len(bank.calls) == 3
    # First 89 days, later only a short overlap.
    assert bank.calls[0]["date_from"] < bank.calls[2]["date_from"]


async def test_learned_merchant_and_ai(hass, entry, bank, ai, today) -> None:
    manager = entry.runtime_data
    food = next(k for k, b in manager.data["budgets"].items() if b["name"] == "Lebensmittel")
    base = {"date": today, "description": "DE12345678901234567890", "status": "BOOK"}
    bank.rows = [{**base, "amount": -5.0, "counterparty": "REWE 1"}]
    await manager.async_sync()
    manager.assign(next(iter(manager.data["transactions"])), "budget", food, True)

    hass.config_entries.async_update_entry(
        entry, options={**entry.options, "ai_transactions": True}
    )
    ai.answer = [[1, "Lebensmittel"], [99, "x"], "junk"]
    bank.rows += [
        {**base, "amount": -7.0, "counterparty": "REWE 2"},
        {**base, "amount": -9.0, "counterparty": "Lidl"},
    ]
    await manager.async_sync()
    assert {t["status"] for t in manager.data["transactions"].values()} == {"budget"}
    assert manager.summary()["spent"][food] == 21
    prompt = ai.calls[0]["instructions"]
    assert "Lidl" in prompt
    assert "REWE" not in prompt  # known through the rule, so not sent
    assert "1234567" not in prompt


async def test_save_checks_input(hass, entry, hass_ws_client) -> None:
    ws = await hass_ws_client(hass)
    item = {
        "name": "Miete",
        "kind": "expense",
        "amount": 900,
        "rhythm": "monthly",
        "month": 1,
        "day": 1,
    }
    await ws.send_json_auto_id({"type": f"{DOMAIN}/save", "kind": "fixed", "item": item})
    assert (await ws.receive_json())["success"]
    assert entry.runtime_data.summary()["fixed"] == 900
    for bad in ({"amount": -1}, {"rhythm": "daily"}, {"id": "nope"}, {"extra": 1}):
        await ws.send_json_auto_id({"type": f"{DOMAIN}/save", "kind": "fixed", "item": item | bad})
        assert not (await ws.receive_json())["success"]


async def test_subscription_survives_reload(hass, entry, hass_ws_client) -> None:
    ws = await hass_ws_client(hass)
    await ws.send_json_auto_id({"type": f"{DOMAIN}/subscribe"})
    assert (await ws.receive_json())["success"]
    assert (await ws.receive_json())["event"]["total_balance"] == 1234.5
    entry.runtime_data.dismiss("expense:x")
    assert (await ws.receive_json())["type"] == "event"
    assert await hass.config_entries.async_reload(entry.entry_id)
    await hass.async_block_till_done()
    assert entry.runtime_data.data["dismissed"] == ["expense:x"]


async def test_remove_leaves_nothing(hass, entry, hass_storage) -> None:
    folder = Path(hass.config.path(DOMAIN))
    await entry.runtime_data.async_store_file(JPEG)
    await hass.config_entries.async_remove(entry.entry_id)
    await hass.async_block_till_done()
    assert DOMAIN not in hass_storage
    assert not folder.exists()  # noqa: ASYNC240
    assert "finanz-cockpit" not in hass.data["frontend_panels"]


async def test_paypal_account_is_recognised(hass: HomeAssistant, bank, ai) -> None:
    """The bank named PayPal is found, and old data is corrected at the start."""
    own = MockConfigEntry(domain="enablebanking", title="PayPal")
    own.add_to_hass(hass)
    paypal = er.async_get(hass).async_get_or_create(
        "sensor", "enablebanking", "pp", suggested_object_id="pp", config_entry=own
    )
    hass.states.async_set(paypal.entity_id, "5", {"currency": "EUR"})
    entry = MockConfigEntry(domain=DOMAIN, options={"accounts": [bank.sensor, paypal.entity_id]})
    entry.add_to_hass(hass)
    assert await async_setup_component(hass, DOMAIN, {})
    await hass.async_block_till_done()

    giro = er.async_get(hass).async_get(bank.sensor).id
    data = entry.runtime_data.data
    day = dt_util.now().date().isoformat()
    for account, name in ((giro, "PayPal Europe"), (paypal.id, "Shop")):
        logic.import_transactions(
            data, account, [{"date": day, "amount": -25, "counterparty": name}], "EUR"
        )
    assert await hass.config_entries.async_reload(entry.entry_id)
    status = {t["account"]: t["status"] for t in entry.runtime_data.data["transactions"].values()}
    assert status == {giro: "transfer", paypal.id: "open"}
