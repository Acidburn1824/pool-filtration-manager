"""Constants for the Pool Filtration Manager integration."""

DOMAIN = "pool_filtration_manager"

# Configuration
CONF_WATER_TEMP_SENSOR = "water_temp_sensor"
CONF_OUTDOOR_TEMP_SENSOR = "outdoor_temp_sensor"
CONF_PUMP_SWITCH = "pump_switch"
CONF_OFF_PEAK_START = "off_peak_start"
CONF_OFF_PEAK_END = "off_peak_end"
CONF_PRIORITY_OFF_PEAK = "priority_off_peak"
CONF_MIN_FILTRATION_TIME = "min_filtration_time"
CONF_MAX_FILTRATION_TIME = "max_filtration_time"

# Defaults
DEFAULT_OFF_PEAK_START = "02:00"
DEFAULT_OFF_PEAK_END = "07:00"
DEFAULT_MIN_FILTRATION_TIME = 4
DEFAULT_MAX_FILTRATION_TIME = 18
DEFAULT_PRIORITY_OFF_PEAK = 80  # % du temps de filtration en HC si possible
