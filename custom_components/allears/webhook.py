"""Webhook handler for AllEars integration."""
import logging
import json
from aiohttp import web
from homeassistant.core import HomeAssistant
from homeassistant.components.http import HomeAssistantView

from .const import EVENT_TYPE

_LOGGER = logging.getLogger(__name__)


class AllEarsWebhookView(HomeAssistantView):
    """Handle AllEars webhook requests."""

    url = "/api/allears/event"
    name = "api:allears:event"
    requires_auth = False

    def __init__(self, hass: HomeAssistant):
        """Initialize the webhook view."""
        self.hass = hass

    async def post(self, request):
        """Handle incoming webhook POST requests."""
        try:
            # Parse JSON payload
            data = await request.json()

            _LOGGER.debug("Received AllEars webhook data: %s", data)

            # Validate required fields
            required_fields = ["flow_name", "sound_class", "timestamp", "action"]
            missing_fields = [field for field in required_fields if field not in data]

            if missing_fields:
                _LOGGER.warning(
                    "Missing required fields in webhook data: %s", missing_fields
                )
                return web.json_response(
                    {"error": f"Missing required fields: {', '.join(missing_fields)}"},
                    status=400,
                )

            # Fire Home Assistant event
            self.hass.bus.fire(EVENT_TYPE, data)

            _LOGGER.info(
                "AllEars event fired: flow_name=%s, sound_class=%s, action=%s",
                data.get("flow_name"),
                data.get("sound_class"),
                data.get("action"),
            )

            return web.json_response(
                {"status": "success", "message": "Event received"}, status=200
            )

        except json.JSONDecodeError:
            _LOGGER.error("Invalid JSON received in webhook request")
            return web.json_response(
                {"error": "Invalid JSON payload"}, status=400
            )
        except Exception as err:
            _LOGGER.error("Error processing webhook request: %s", err)
            return web.json_response(
                {"error": "Internal server error"}, status=500
            )


async def async_register_webhook(hass: HomeAssistant):
    """Register the AllEars webhook endpoint."""
    _LOGGER.info("Registering AllEars webhook at /api/allears/event")
    hass.http.register_view(AllEarsWebhookView(hass))
