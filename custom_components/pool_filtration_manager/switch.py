"""Switch platform for Pool Filtration Manager."""
from __future__ import annotations

from datetime import datetime, time, timedelta
import logging
from typing import Any

from homeassistant.components.switch import SwitchEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.event import async_track_time_interval
from homeassistant.util import dt as dt_util

from .const import (
    DOMAIN,
    CONF_PUMP_SWITCH,
    CONF_OFF_PEAK_START,
    CONF_OFF_PEAK_END,
    CONF_PRIORITY_OFF_PEAK,
)

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the Pool Filtration Manager switch."""
    coordinator = hass.data[DOMAIN][entry.entry_id]
    
    async_add_entities([PoolFiltrationSwitch(coordinator, entry)], True)


class PoolFiltrationSwitch(SwitchEntity):
    """Representation of a Pool Filtration Manager switch."""

    _attr_has_entity_name = True
    _attr_name = "Automatic Filtration"

    def __init__(self, coordinator, entry: ConfigEntry) -> None:
        """Initialize the switch."""
        self.coordinator = coordinator
        self.entry = entry
        self._attr_unique_id = f"{entry.entry_id}_auto_filtration"
        self._is_on = False
        self._filtration_schedule = []
        self._pump_entity_id = entry.data[CONF_PUMP_SWITCH]
        
        # Track time to update pump state
        self._unsub_time_tracker = None

    async def async_added_to_hass(self) -> None:
        """Run when entity about to be added."""
        await super().async_added_to_hass()
        
        # Update schedule every minute
        self._unsub_time_tracker = async_track_time_interval(
            self.hass,
            self._async_update_pump_state,
            timedelta(minutes=1),
        )
        
        # Initial schedule calculation
        await self._async_calculate_schedule()

    async def async_will_remove_from_hass(self) -> None:
        """Run when entity will be removed."""
        if self._unsub_time_tracker:
            self._unsub_time_tracker()

    @property
    def is_on(self) -> bool:
        """Return true if the switch is on."""
        return self._is_on

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Return the state attributes."""
        filtration_time = self.coordinator.data.get("filtration_time", 0)
        water_temp = self.coordinator.data.get("water_temp", 0)
        
        return {
            "filtration_time_required": f"{filtration_time:.1f}h",
            "water_temperature": water_temp,
            "schedule": [
                f"{s['start'].strftime('%H:%M')}-{s['end'].strftime('%H:%M')}"
                for s in self._filtration_schedule
            ],
            "off_peak_percentage": self._calculate_off_peak_percentage(),
        }

    async def async_turn_on(self, **kwargs: Any) -> None:
        """Turn on the automatic filtration."""
        self._is_on = True
        await self._async_calculate_schedule()
        await self._async_update_pump_state()
        self.async_write_ha_state()

    async def async_turn_off(self, **kwargs: Any) -> None:
        """Turn off the automatic filtration."""
        self._is_on = False
        # Turn off pump
        await self.hass.services.async_call(
            "switch",
            "turn_off",
            {"entity_id": self._pump_entity_id},
            blocking=True,
        )
        self.async_write_ha_state()

    async def _async_calculate_schedule(self) -> None:
        """Calculate the filtration schedule based on temperature."""
        if not self._is_on:
            return

        filtration_time = self.coordinator.data.get("filtration_time", 8.0)
        
        # Récupération des heures creuses
        off_peak_start_str = self.entry.data.get(CONF_OFF_PEAK_START, "02:00")
        off_peak_end_str = self.entry.data.get(CONF_OFF_PEAK_END, "07:00")
        priority_off_peak = self.entry.data.get(CONF_PRIORITY_OFF_PEAK, 80)
        
        # Conversion en time objects
        off_peak_start = datetime.strptime(off_peak_start_str, "%H:%M").time()
        off_peak_end = datetime.strptime(off_peak_end_str, "%H:%M").time()
        
        # Calcul des heures en HC et HP
        off_peak_hours = (
            datetime.combine(datetime.today(), off_peak_end)
            - datetime.combine(datetime.today(), off_peak_start)
        ).total_seconds() / 3600
        
        # Temps souhaité en HC
        time_off_peak = min(off_peak_hours, filtration_time * (priority_off_peak / 100))
        time_normal = filtration_time - time_off_peak
        
        self._filtration_schedule = []
        
        # Période HC
        if time_off_peak > 0:
            now = dt_util.now()
            start_dt = datetime.combine(now.date(), off_peak_start)
            end_dt = start_dt + timedelta(hours=time_off_peak)
            
            self._filtration_schedule.append({
                "start": start_dt.time(),
                "end": end_dt.time(),
                "type": "off_peak",
            })
        
        # Période HP (en journée, par exemple 14h-18h)
        if time_normal > 0:
            now = dt_util.now()
            # Commencer à 14h pour période la plus chaude
            start_dt = datetime.combine(now.date(), time(14, 0))
            end_dt = start_dt + timedelta(hours=time_normal)
            
            self._filtration_schedule.append({
                "start": start_dt.time(),
                "end": end_dt.time(),
                "type": "normal",
            })

        _LOGGER.info("Filtration schedule calculated: %s", self._filtration_schedule)

    async def _async_update_pump_state(self, now=None) -> None:
        """Update the pump state based on schedule."""
        if not self._is_on:
            return

        current_time = dt_util.now().time()
        should_run = False
        
        for period in self._filtration_schedule:
            start = period["start"]
            end = period["end"]
            
            # Gestion du cas où la période traverse minuit
            if start <= end:
                if start <= current_time < end:
                    should_run = True
                    break
            else:  # Traverse minuit
                if current_time >= start or current_time < end:
                    should_run = True
                    break
        
        # Vérifier l'état actuel de la pompe
        pump_state = self.hass.states.get(self._pump_entity_id)
        is_pump_on = pump_state and pump_state.state == "on"
        
        # Agir seulement si changement nécessaire
        if should_run and not is_pump_on:
            await self.hass.services.async_call(
                "switch",
                "turn_on",
                {"entity_id": self._pump_entity_id},
                blocking=True,
            )
            _LOGGER.info("Turning on pool pump")
        elif not should_run and is_pump_on:
            await self.hass.services.async_call(
                "switch",
                "turn_off",
                {"entity_id": self._pump_entity_id},
                blocking=True,
            )
            _LOGGER.info("Turning off pool pump")

    def _calculate_off_peak_percentage(self) -> float:
        """Calculate percentage of filtration in off-peak hours."""
        total_time = 0
        off_peak_time = 0
        
        for period in self._filtration_schedule:
            duration = (
                datetime.combine(datetime.today(), period["end"])
                - datetime.combine(datetime.today(), period["start"])
            ).total_seconds() / 3600
            
            total_time += duration
            if period["type"] == "off_peak":
                off_peak_time += duration
        
        if total_time > 0:
            return round((off_peak_time / total_time) * 100, 1)
        return 0

    @callback
    def _handle_coordinator_update(self) -> None:
        """Handle updated data from the coordinator."""
        self.hass.async_create_task(self._async_calculate_schedule())
        self.async_write_ha_state()
