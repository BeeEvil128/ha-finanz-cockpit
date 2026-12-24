"""Sensors with the most important figures, for dashboards and automations."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorEntityDescription,
    SensorStateClass,
)
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.device_registry import DeviceEntryType, DeviceInfo
from homeassistant.helpers.dispatcher import async_dispatcher_connect
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from .const import DOMAIN, SIGNAL_UPDATED
from .manager import FinanzConfigEntry, FinanzManager


@dataclass(frozen=True, kw_only=True)
class FinanzSensorDescription(SensorEntityDescription):
    """Describe where a sensor gets its value from."""

    value: Callable[[FinanzManager, dict[str, Any]], float | None]
    attributes: Callable[[dict[str, Any]], dict[str, Any]] | None = None


MONEY: dict[str, Any] = {
    "device_class": SensorDeviceClass.MONETARY,
    "state_class": SensorStateClass.TOTAL,
    "suggested_display_precision": 2,
}

SENSORS = (
    FinanzSensorDescription(key="free", value=lambda _m, s: s["free"], **MONEY),
    FinanzSensorDescription(key="balance", value=lambda m, _s: m.total_balance(), **MONEY),
    FinanzSensorDescription(
        key="spent", value=lambda _m, s: round(s["budgets_spent"] + s["unassigned"], 2), **MONEY
    ),
    FinanzSensorDescription(
        key="upcoming",
        value=lambda _m, s: s["upcoming_total"],
        attributes=lambda s: {
            "bills": [{k: u[k] for k in ("name", "amount", "due")} for u in s["upcoming"]]
        },
        **MONEY,
    ),
    FinanzSensorDescription(
        key="unassigned_count",
        value=lambda _m, s: s["open_count"],
        state_class=SensorStateClass.MEASUREMENT,
    ),
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: FinanzConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Add the sensors."""
    async_add_entities(FinanzSensor(entry, description) for description in SENSORS)


class FinanzSensor(SensorEntity):
    """One figure of the cockpit."""

    entity_description: FinanzSensorDescription
    _attr_has_entity_name = True
    _attr_should_poll = False
    _unrecorded_attributes = frozenset({"bills"})

    def __init__(self, entry: FinanzConfigEntry, description: FinanzSensorDescription) -> None:
        """Initialize."""
        self.entity_description = description
        self._manager = entry.runtime_data
        self._attr_translation_key = description.key
        self._attr_unique_id = f"{entry.entry_id}_{description.key}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)},
            name="Finanz-Cockpit",
            entry_type=DeviceEntryType.SERVICE,
            configuration_url="homeassistant://finanz-cockpit",
        )
        if description.device_class is SensorDeviceClass.MONETARY:
            self._attr_native_unit_of_measurement = self._manager.currency

    async def async_added_to_hass(self) -> None:
        """Follow the changes."""
        self.async_on_remove(async_dispatcher_connect(self.hass, SIGNAL_UPDATED, self._refresh))
        self._calculate()

    def _calculate(self) -> None:
        summary = self._manager.summary()
        self._attr_native_value = self.entity_description.value(self._manager, summary)
        if self.entity_description.attributes:
            self._attr_extra_state_attributes = self.entity_description.attributes(summary)

    @callback
    def _refresh(self) -> None:
        self._calculate()
        self.async_write_ha_state()
