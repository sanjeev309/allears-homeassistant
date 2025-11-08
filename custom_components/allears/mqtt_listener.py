"""MQTT listener for AllEars integration."""
import logging
import json
from homeassistant.core import HomeAssistant
from homeassistant.components import mqtt

from .const import EVENT_TYPE

_LOGGER = logging.getLogger(__name__)


async def async_setup_mqtt_listener(hass: HomeAssistant, mqtt_topic: str):
    """Set up MQTT listener for AllEars events."""

    async def message_received(msg):
        """Handle new MQTT messages."""
        try:
            # Parse the MQTT message payload
            data = json.loads(msg.payload)

            _LOGGER.debug("Received AllEars MQTT message: %s", data)

            # Validate required fields
            required_fields = ["flow_name", "sound_class", "timestamp", "action"]
            missing_fields = [field for field in required_fields if field not in data]

            if missing_fields:
                _LOGGER.warning(
                    "Missing required fields in MQTT message: %s", missing_fields
                )
                return

            # Fire Home Assistant event
            hass.bus.fire(EVENT_TYPE, data)

            _LOGGER.info(
                "AllEars event fired from MQTT: flow_name=%s, sound_class=%s, action=%s",
                data.get("flow_name"),
                data.get("sound_class"),
                data.get("action"),
            )

        except json.JSONDecodeError:
            _LOGGER.error("Invalid JSON received in MQTT message: %s", msg.payload)
        except Exception as err:
            _LOGGER.error("Error processing MQTT message: %s", err)

    # Subscribe to MQTT topic
    _LOGGER.info("Subscribing to MQTT topic: %s", mqtt_topic)
    await mqtt.async_subscribe(hass, mqtt_topic, message_received)
