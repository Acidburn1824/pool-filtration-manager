"""Pool Filtration Manager integration."""
from __future__ import annotations

import logging
from datetime import timedelta

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant
from homeassistant.helpers.update_coordinator import (
    DataUpdateCoordinator,
    UpdateFailed,
)

from .const import DOMAIN

_LOGGER = logging.getLogger(__name__)

PLATFORMS: list[Platform] = [Platform.SWITCH, Platform.SENSOR]


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up Pool Filtration Manager from a config entry."""
    hass.data.setdefault(DOMAIN, {})
    
    coordinator = PoolFiltrationCoordinator(hass, entry)
    await coordinator.async_config_entry_first_refresh()
    
    hass.data[DOMAIN][entry.entry_id] = coordinator
    
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload a config entry."""
    if unload_ok := await hass.config_entries.async_unload_platforms(entry, PLATFORMS):
        hass.data[DOMAIN].pop(entry.entry_id)
    
    return unload_ok


class PoolFiltrationCoordinator(DataUpdateCoordinator):
    """Class to manage fetching data from the pool sensors."""

    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        """Initialize."""
        self.entry = entry
        super().__init__(
            hass,
            _LOGGER,
            name=DOMAIN,
            update_interval=timedelta(minutes=5),
        )

    async def _async_update_data(self):
        """Update data via library."""
        try:
            # Récupération des données des capteurs
            water_temp_entity = self.entry.data.get("water_temp_sensor")
            outdoor_temp_entity = self.entry.data.get("outdoor_temp_sensor")
            
            water_temp = None
            outdoor_temp = None
            
            if water_temp_entity:
                state = self.hass.states.get(water_temp_entity)
                if state and state.state not in ["unknown", "unavailable"]:
                    water_temp = float(state.state)
            
            if outdoor_temp_entity:
                state = self.hass.states.get(outdoor_temp_entity)
                if state and state.state not in ["unknown", "unavailable"]:
                    outdoor_temp = float(state.state)
            
            return {
                "water_temp": water_temp,
                "outdoor_temp": outdoor_temp,
                "filtration_time": self._calculate_filtration_time(water_temp, outdoor_temp),
            }
        except Exception as err:
            raise UpdateFailed(f"Error communicating with API: {err}") from err

    def _calculate_filtration_time(self, water_temp: float | None, outdoor_temp: float | None) -> float:
        """Calculate required filtration time based on temperatures."""
        if water_temp is None:
            return 8.0  # Temps par défaut
        
        # Formule : Température de l'eau / 2 (règle classique)
        base_time = water_temp / 2
        
        # Ajustement selon température extérieure
        if outdoor_temp is not None:
            if outdoor_temp > 30:
                base_time *= 1.2
            elif outdoor_temp > 25:
                base_time *= 1.1
        
        # Minimum 4h, maximum 18h
        return max(4.0, min(18.0, base_time))
