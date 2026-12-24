"""Finanz-Cockpit: household finances from bank accounts and receipt photos."""

from __future__ import annotations

from pathlib import Path
import shutil

from homeassistant.components import frontend, panel_custom
from homeassistant.components.http import StaticPathConfig
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant, ServiceCall
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers.typing import ConfigType
from homeassistant.loader import async_get_integration

from . import api
from .const import CONF_ALL_USERS, DOMAIN
from .manager import FinanzConfigEntry, FinanzManager, data_store, error, file_folder, get_manager

CONFIG_SCHEMA = cv.config_entry_only_config_schema(DOMAIN)
PLATFORMS = [Platform.SENSOR]
PANEL_URL = "finanz-cockpit"
STATIC_URL = f"/{DOMAIN}_static"


async def async_setup(hass: HomeAssistant, config: ConfigType) -> bool:
    """Set up what exists once: files, commands and the action."""
    await hass.http.async_register_static_paths(
        [StaticPathConfig(STATIC_URL, str(Path(__file__).parent / "frontend"), True)]
    )
    api.async_register(hass)

    async def sync(_call: ServiceCall) -> None:
        if (manager := get_manager(hass)) is None:
            raise error("not_loaded")
        await manager.async_sync()

    hass.services.async_register(DOMAIN, "sync", sync)
    return True


async def async_setup_entry(hass: HomeAssistant, entry: FinanzConfigEntry) -> bool:
    """Set up the cockpit and its page in the sidebar."""
    manager = FinanzManager(hass, entry)
    await manager.async_start()
    entry.runtime_data = manager
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    version = (await async_get_integration(hass, DOMAIN)).version
    await panel_custom.async_register_panel(
        hass,
        frontend_url_path=PANEL_URL,
        webcomponent_name="finanz-cockpit-panel",
        sidebar_title="Finanzen" if hass.config.language.startswith("de") else "Finances",
        sidebar_icon="mdi:finance",
        module_url=f"{STATIC_URL}/panel.js?v={version}",
        require_admin=not entry.options.get(CONF_ALL_USERS, False),
    )
    return True


async def async_unload_entry(hass: HomeAssistant, entry: FinanzConfigEntry) -> bool:
    """Remove the page and save."""
    if not await hass.config_entries.async_unload_platforms(entry, PLATFORMS):
        return False
    frontend.async_remove_panel(hass, PANEL_URL)
    await entry.runtime_data.async_stop()
    return True


async def async_remove_entry(hass: HomeAssistant, entry: FinanzConfigEntry) -> None:
    """Leave nothing behind: financial data goes with the integration."""
    await data_store(hass).async_remove()
    await hass.async_add_executor_job(shutil.rmtree, file_folder(hass), True)
