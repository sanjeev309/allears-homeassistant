"""The AllEars integration."""
import logging
from homeassistant.core import HomeAssistant
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform

from .const import (
    DOMAIN,
    CONFIG_SCHEMA,
    CONF_WEBHOOK_ENABLED,
    CONF_MQTT_ENABLED,
    CONF_MQTT_TOPIC,
    DEFAULT_WEBHOOK_ENABLED,
    DEFAULT_MQTT_ENABLED,
    DEFAULT_MQTT_TOPIC,
)
from .webhook import async_register_webhook
from .mqtt_listener import async_setup_mqtt_listener

_LOGGER = logging.getLogger(__name__)

__all__ = ["CONFIG_SCHEMA"]


async def async_setup(hass: HomeAssistant, config: dict):
    """Set up the AllEars integration."""
    _LOGGER.info("Setting up AllEars integration")

    # Get configuration
    conf = config.get(DOMAIN, {})
    webhook_enabled = conf.get(CONF_WEBHOOK_ENABLED, DEFAULT_WEBHOOK_ENABLED)
    mqtt_enabled = conf.get(CONF_MQTT_ENABLED, DEFAULT_MQTT_ENABLED)
    mqtt_topic = conf.get(CONF_MQTT_TOPIC, DEFAULT_MQTT_TOPIC)

    _LOGGER.debug(
        "AllEars configuration: webhook_enabled=%s, mqtt_enabled=%s, mqtt_topic=%s",
        webhook_enabled,
        mqtt_enabled,
        mqtt_topic,
    )

    # Register webhook if enabled
    if webhook_enabled:
        await async_register_webhook(hass)
        _LOGGER.info("AllEars webhook registered successfully")

    # Set up MQTT listener if enabled
    if mqtt_enabled:
        # Check if MQTT integration is available
        if "mqtt" not in hass.config.components:
            _LOGGER.error(
                "MQTT integration not found. Please set up MQTT first to use MQTT features."
            )
        else:
            await async_setup_mqtt_listener(hass, mqtt_topic)
            _LOGGER.info("AllEars MQTT listener set up successfully")

    return True


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry):
    """Set up AllEars from a config entry."""
    # This integration uses YAML configuration, not config entries
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry):
    """Unload a config entry."""
    return True
