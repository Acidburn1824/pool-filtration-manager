"""Sensor platform for Pool Filtration Manager."""
from __future__ import annotations

import logging

from homeassistant.components.sensor import SensorEntity, SensorStateClass
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import UnitOfTime
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the Pool Filtration Manager sensors."""
    coordinator = hass.data[DOMAIN][entry.entry_id]
    
    async_add_entities(
        [
            PoolFiltrationTimeSensor(coordinator, entry),
        ],
        True,
    )


class PoolFiltrationTimeSensor(CoordinatorEntity, SensorEntity):
    """Sensor showing required filtration time."""

    _attr_has_entity_name = True
    _attr_name = "Required Filtration Time"
    _attr_native_unit_of_measurement = UnitOfTime.HOURS
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_icon = "mdi:clock-outline"

    def __init__(self, coordinator, entry: ConfigEntry) -> None:
        """Initialize the sensor."""
        super().__init__(coordinator)
        self.entry = entry
        self._attr_unique_id = f"{entry.entry_id}_filtration_time"

    @property
    def native_value(self) -> float | None:
        """Return the state of the sensor."""
        return self.coordinator.data.get("filtration_time")

    @property
    def extra_state_attributes(self) -> dict:
        """Return additional attributes."""
        return {
            "water_temperature": self.coordinator.data.get("water_temp"),
            "outdoor_temperature": self.coordinator.data.get("outdoor_temp"),
        }
