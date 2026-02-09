"""Config flow for Pool Filtration Manager integration."""
from __future__ import annotations

import logging
from typing import Any

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.core import callback
from homeassistant.data_entry_flow import FlowResult
from homeassistant.helpers import selector

from .const import (
    DOMAIN,
    CONF_WATER_TEMP_SENSOR,
    CONF_OUTDOOR_TEMP_SENSOR,
    CONF_PUMP_SWITCH,
    CONF_OFF_PEAK_START,
    CONF_OFF_PEAK_END,
    CONF_PRIORITY_OFF_PEAK,
    CONF_MIN_FILTRATION_TIME,
    CONF_MAX_FILTRATION_TIME,
    DEFAULT_OFF_PEAK_START,
    DEFAULT_OFF_PEAK_END,
    DEFAULT_MIN_FILTRATION_TIME,
    DEFAULT_MAX_FILTRATION_TIME,
    DEFAULT_PRIORITY_OFF_PEAK,
)

_LOGGER = logging.getLogger(__name__)


class PoolFiltrationConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for Pool Filtration Manager."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Handle the initial step."""
        errors: dict[str, str] = {}

        if user_input is not None:
            return self.async_create_entry(
                title="Pool Filtration Manager",
                data=user_input,
            )

        data_schema = vol.Schema(
            {
                vol.Required(CONF_WATER_TEMP_SENSOR): selector.EntitySelector(
                    selector.EntitySelectorConfig(domain="sensor", device_class="temperature")
                ),
                vol.Optional(CONF_OUTDOOR_TEMP_SENSOR): selector.EntitySelector(
                    selector.EntitySelectorConfig(domain="sensor", device_class="temperature")
                ),
                vol.Required(CONF_PUMP_SWITCH): selector.EntitySelector(
                    selector.EntitySelectorConfig(domain="switch")
                ),
                vol.Required(CONF_OFF_PEAK_START, default=DEFAULT_OFF_PEAK_START): selector.TimeSelector(),
                vol.Required(CONF_OFF_PEAK_END, default=DEFAULT_OFF_PEAK_END): selector.TimeSelector(),
                vol.Required(
                    CONF_PRIORITY_OFF_PEAK, default=DEFAULT_PRIORITY_OFF_PEAK
                ): selector.NumberSelector(
                    selector.NumberSelectorConfig(
                        min=0, max=100, step=5, unit_of_measurement="%", mode="slider"
                    )
                ),
                vol.Required(
                    CONF_MIN_FILTRATION_TIME, default=DEFAULT_MIN_FILTRATION_TIME
                ): selector.NumberSelector(
                    selector.NumberSelectorConfig(
                        min=2, max=12, step=1, unit_of_measurement="h", mode="box"
                    )
                ),
                vol.Required(
                    CONF_MAX_FILTRATION_TIME, default=DEFAULT_MAX_FILTRATION_TIME
                ): selector.NumberSelector(
                    selector.NumberSelectorConfig(
                        min=6, max=24, step=1, unit_of_measurement="h", mode="box"
                    )
                ),
            }
        )

        return self.async_show_form(
            step_id="user", data_schema=data_schema, errors=errors
        )

    @staticmethod
    @callback
    def async_get_options_flow(
        config_entry: config_entries.ConfigEntry,
    ) -> PoolFiltrationOptionsFlow:
        """Get the options flow for this handler."""
        return PoolFiltrationOptionsFlow(config_entry)


class PoolFiltrationOptionsFlow(config_entries.OptionsFlow):
    """Handle options flow for Pool Filtration Manager."""

    def __init__(self, config_entry: config_entries.ConfigEntry) -> None:
        """Initialize options flow."""
        self.config_entry = config_entry

    async def async_step_init(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Manage the options."""
        if user_input is not None:
            return self.async_create_entry(title="", data=user_input)

        data_schema = vol.Schema(
            {
                vol.Required(
                    CONF_OFF_PEAK_START,
                    default=self.config_entry.data.get(CONF_OFF_PEAK_START, DEFAULT_OFF_PEAK_START),
                ): selector.TimeSelector(),
                vol.Required(
                    CONF_OFF_PEAK_END,
                    default=self.config_entry.data.get(CONF_OFF_PEAK_END, DEFAULT_OFF_PEAK_END),
                ): selector.TimeSelector(),
                vol.Required(
                    CONF_PRIORITY_OFF_PEAK,
                    default=self.config_entry.data.get(CONF_PRIORITY_OFF_PEAK, DEFAULT_PRIORITY_OFF_PEAK),
                ): selector.NumberSelector(
                    selector.NumberSelectorConfig(
                        min=0, max=100, step=5, unit_of_measurement="%", mode="slider"
                    )
                ),
            }
        )

        return self.async_show_form(step_id="init", data_schema=data_schema)
