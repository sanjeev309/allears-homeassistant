"""Constants for the AllEars integration."""
import voluptuous as vol
import homeassistant.helpers.config_validation as cv

DOMAIN = "allears"

# Configuration keys
CONF_WEBHOOK_ENABLED = "webhook_enabled"
CONF_MQTT_ENABLED = "mqtt_enabled"
CONF_MQTT_TOPIC = "mqtt_topic"

# Defaults
DEFAULT_WEBHOOK_ENABLED = True
DEFAULT_MQTT_ENABLED = False
DEFAULT_MQTT_TOPIC = "allears/events"

# Event
EVENT_TYPE = "allears_event"

# Webhook
WEBHOOK_ID = "allears_webhook"
WEBHOOK_PATH = "/api/allears/event"

# Configuration schema
CONFIG_SCHEMA = vol.Schema(
    {
        DOMAIN: vol.Schema(
            {
                vol.Optional(
                    CONF_WEBHOOK_ENABLED, default=DEFAULT_WEBHOOK_ENABLED
                ): cv.boolean,
                vol.Optional(
                    CONF_MQTT_ENABLED, default=DEFAULT_MQTT_ENABLED
                ): cv.boolean,
                vol.Optional(
                    CONF_MQTT_TOPIC, default=DEFAULT_MQTT_TOPIC
                ): cv.string,
            }
        )
    },
    extra=vol.ALLOW_EXTRA,
)
