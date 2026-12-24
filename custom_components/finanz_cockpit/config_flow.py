"""Setup of Finanz-Cockpit: one form, filled in as far as possible."""

from __future__ import annotations

from typing import Any

from homeassistant.config_entries import (
    ConfigEntry,
    ConfigFlow,
    ConfigFlowResult,
    OptionsFlowWithReload,
)
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers import selector
import probatio as vol

from .const import (
    BANK_DOMAIN,
    CONF_ACCOUNTS,
    CONF_AI_ENTITY,
    CONF_AI_TRANSACTIONS,
    CONF_ALL_USERS,
    CONF_KEEP_IMAGES,
    DOMAIN,
)

LINKS = {
    "bank_url": "https://github.com/SurfHost/ha-enablebanking",
    "ai_url": "https://www.home-assistant.io/integrations/ai_task/",
}


def _suggested(hass: HomeAssistant) -> dict[str, Any]:
    """Find the bank accounts and an AI that can read pictures."""
    accounts = sorted(
        known.entity_id
        for known in er.async_get(hass).entities.values()
        if known.platform == BANK_DOMAIN and known.domain == "sensor" and not known.disabled
    )
    result: dict[str, Any] = {CONF_ACCOUNTS: accounts}
    if not (states := hass.states.async_all("ai_task")):
        return result
    # Imported only now: the setup must also work in a house without any AI.
    from homeassistant.components.ai_task import AITaskEntityFeature

    for state in states:
        features = state.attributes.get("supported_features", 0)
        if (
            features & AITaskEntityFeature.GENERATE_DATA
            and features & AITaskEntityFeature.SUPPORT_ATTACHMENTS
        ):
            result[CONF_AI_ENTITY] = state.entity_id
            break
    return result


SCHEMA = vol.Schema(
    {
        vol.Optional(CONF_ACCOUNTS, default=list): selector.EntitySelector(
            selector.EntitySelectorConfig(
                filter=[{"domain": "sensor", "device_class": "monetary"}], multiple=True
            )
        ),
        vol.Optional(CONF_AI_ENTITY): selector.EntitySelector(
            selector.EntitySelectorConfig(domain="ai_task")
        ),
        vol.Required(CONF_AI_TRANSACTIONS, default=False): selector.BooleanSelector(),
        vol.Required(CONF_ALL_USERS, default=False): selector.BooleanSelector(),
        vol.Required(CONF_KEEP_IMAGES, default=True): selector.BooleanSelector(),
    }
)


class FinanzConfigFlow(ConfigFlow, domain=DOMAIN):
    """Set up the cockpit."""

    VERSION = 1

    async def async_step_user(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        """Show the only step."""
        if user_input is not None:
            return self.async_create_entry(title="Finanz-Cockpit", data={}, options=user_input)
        return self.async_show_form(
            step_id="user",
            data_schema=self.add_suggested_values_to_schema(SCHEMA, _suggested(self.hass)),
            description_placeholders=LINKS,
        )

    @staticmethod
    @callback
    def async_get_options_flow(config_entry: ConfigEntry) -> FinanzOptionsFlow:
        """Return the settings."""
        return FinanzOptionsFlow()


class FinanzOptionsFlow(OptionsFlowWithReload):
    """Change the same settings later."""

    async def async_step_init(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        """Show the settings."""
        if user_input is not None:
            return self.async_create_entry(data=user_input)
        return self.async_show_form(
            step_id="init",
            data_schema=self.add_suggested_values_to_schema(SCHEMA, self.config_entry.options),
            description_placeholders=LINKS,
        )
