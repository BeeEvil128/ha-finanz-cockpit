"""A pretend bank and AI, so the tests need no account anywhere."""

import json
from types import SimpleNamespace

from homeassistant.components import ai_task
from homeassistant.core import HomeAssistant, SupportsResponse
from homeassistant.helpers import entity_registry as er
from homeassistant.setup import async_setup_component
from homeassistant.util import dt as dt_util
import pytest
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.finanz_cockpit.const import DOMAIN

JPEG = b"\xff\xd8\xff\xe0" + b"0" * 100


@pytest.fixture(autouse=True)
def _custom(enable_custom_integrations, tmp_path, hass: HomeAssistant) -> None:
    """Allow custom integrations; keep files out of the shared test folder."""
    hass.config.config_dir = str(tmp_path)
    hass.config.currency = "EUR"
    hass.config.language = "de"


@pytest.fixture
def bank(hass: HomeAssistant) -> SimpleNamespace:
    """Register the action of Enable Banking."""
    result = SimpleNamespace(rows=[], calls=[], error=None)
    entry = MockConfigEntry(domain="enablebanking")
    entry.add_to_hass(hass)
    known = er.async_get(hass).async_get_or_create(
        "sensor", "enablebanking", "giro", suggested_object_id="giro", config_entry=entry
    )
    result.sensor = known.entity_id
    hass.states.async_set(
        known.entity_id, "1234.5", {"unit_of_measurement": "€", "currency": "EUR"}
    )

    async def get_transactions(call):
        result.calls.append(dict(call.data))
        if result.error:
            raise result.error
        return {"transactions": result.rows}

    hass.services.async_register(
        "enablebanking",
        "get_transactions",
        get_transactions,
        supports_response=SupportsResponse.ONLY,
    )
    return result


@pytest.fixture
def ai(monkeypatch) -> SimpleNamespace:
    """Answer AI tasks."""
    result = SimpleNamespace(answer={}, calls=[])

    async def generate(hass, **kwargs):
        result.calls.append(kwargs)
        return SimpleNamespace(data={"result": json.dumps(result.answer)})

    monkeypatch.setattr(ai_task, "async_generate_data", generate)
    return result


@pytest.fixture
async def entry(hass: HomeAssistant, bank, ai) -> MockConfigEntry:
    """Set up the cockpit."""
    result = MockConfigEntry(
        domain=DOMAIN,
        options={"accounts": [bank.sensor], "ai_entity": "ai_task.test", "keep_images": True},
    )
    result.add_to_hass(hass)
    assert await async_setup_component(hass, DOMAIN, {})
    await hass.async_block_till_done()
    return result


@pytest.fixture
def today() -> str:
    """Return the local day."""
    return dt_util.now().date().isoformat()
