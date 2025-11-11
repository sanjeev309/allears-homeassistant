# AllEars Home Assistant Integration

A custom Home Assistant integration that connects with the AllEars Android app to receive sound detection events and trigger automations.

## Features

- **Webhook Support**: Receive events from AllEars app via HTTP POST requests (**Current Method**)
- **MQTT Support**: Optional MQTT listener for event streaming (*Future - when app adds MQTT support*)
- **Event-Based Triggers**: Use AllEars events in Home Assistant automations
- **Easy Configuration**: Simple YAML-based configuration
- **Debug Logging**: Comprehensive logging for troubleshooting

> **⚠️ Note**: Currently, the AllEars app only supports webhooks. MQTT support is built into this integration for future use when the app adds MQTT functionality.

## Installation

### Method 1: HACS (Recommended)

1. Open HACS in your Home Assistant instance
2. Click on "Integrations"
3. Click the three dots in the top right corner
4. Select "Custom repositories"
5. Add this repository URL: `https://github.com/sanjeev309/allears-homeassistant`
6. Select category "Integration"
7. Click "Add"
8. Find "AllEars" in the integration list and click "Download"
9. Restart Home Assistant

### Method 2: Manual Installation

1. Copy the `custom_components/allears` folder to your Home Assistant's `custom_components` directory
2. Restart Home Assistant

## Configuration

Add the following to your `configuration.yaml`:

```yaml
allears:
```

That's it! The integration will use webhook by default, which is the **recommended and currently only supported method** by the AllEars app.

### Configuration Options

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `webhook_enabled` | boolean | `true` | Enable webhook endpoint for receiving events |
| `mqtt_enabled` | boolean | `false` | Enable MQTT listener (*not yet supported by AllEars app*) |
| `mqtt_topic` | string | `allears/events` | MQTT topic to subscribe to (*future use*) |

### Advanced Configuration

If you need to customize (rarely needed):

```yaml
allears:
  webhook_enabled: true
  mqtt_enabled: false
  mqtt_topic: allears/events
```

### MQTT Configuration (Future Use)

> **⚠️ Important**: The AllEars app does not currently support MQTT. This configuration is available for future use.

When the AllEars app adds MQTT support, you can enable it:

```yaml
allears:
  webhook_enabled: true
  mqtt_enabled: true
  mqtt_topic: allears/events
```

## Webhook Usage

### Webhook Endpoint

The integration creates a webhook endpoint at:

```
http://YOUR_HOME_ASSISTANT_URL/api/allears/event
```

### Configure AllEars App

In the AllEars Android app, configure the webhook URL to point to your Home Assistant instance:

```
http://YOUR_HOME_ASSISTANT_IP:8123/api/allears/event
```

**Note**: If you have SSL/HTTPS enabled, use `https://` instead of `http://`.

### Event Payload Format

The AllEars app should send POST requests with the following JSON payload:

```json
{
  "flow_name": "Bedroom Alert",
  "sound_class": "glass_break",
  "timestamp": "2025-11-08T19:42:15Z",
  "action": "triggered"
}
```

#### Required Fields

- `flow_name`: Name of the AllEars detection flow
- `sound_class`: Type of sound detected (e.g., "glass_break", "smoke_alarm", "dog_bark")
- `timestamp`: ISO 8601 timestamp of when the event occurred
- `action`: Action type (e.g., "triggered", "stopped")

## Automation Examples

### Example 1: Turn on lights when glass breaks

```yaml
automation:
  - alias: "Glass Break Alert"
    trigger:
      platform: event
      event_type: allears_event
      event_data:
        sound_class: glass_break
    action:
      - service: light.turn_on
        target:
          entity_id: light.hallway
      - service: notify.mobile_app
        data:
          message: "Glass break detected in {{ trigger.event.data.flow_name }}"
          title: "Security Alert"
```

### Example 2: Respond to smoke alarm

```yaml
automation:
  - alias: "Smoke Alarm Response"
    trigger:
      platform: event
      event_type: allears_event
      event_data:
        sound_class: smoke_alarm
    action:
      - service: light.turn_on
        target:
          area_id: all
      - service: notify.all_devices
        data:
          message: "SMOKE ALARM DETECTED!"
          title: "EMERGENCY"
      - service: switch.turn_off
        target:
          entity_id: switch.stove
```

### Example 3: Baby crying alert

```yaml
automation:
  - alias: "Baby Monitor Alert"
    trigger:
      platform: event
      event_type: allears_event
      event_data:
        sound_class: baby_cry
        flow_name: "Nursery Monitor"
    action:
      - service: light.turn_on
        target:
          entity_id: light.nursery
        data:
          brightness: 50
      - service: notify.mobile_app_parent_phone
        data:
          message: "Baby is crying"
          title: "Baby Monitor"
```

### Example 4: Multiple sound classes

```yaml
automation:
  - alias: "Security Sounds Alert"
    trigger:
      platform: event
      event_type: allears_event
    condition:
      condition: template
      value_template: >
        {{ trigger.event.data.sound_class in ['glass_break', 'door_slam', 'gunshot'] }}
    action:
      - service: alarm_control_panel.alarm_trigger
        target:
          entity_id: alarm_control_panel.home
      - service: camera.record
        target:
          entity_id: camera.front_door
      - service: notify.security_team
        data:
          message: "Security event: {{ trigger.event.data.sound_class }}"
```

### Example 5: Using flow name to target specific rooms

```yaml
automation:
  - alias: "Room-Specific Sound Alert"
    trigger:
      platform: event
      event_type: allears_event
    action:
      - service: notify.mobile_app
        data:
          message: "{{ trigger.event.data.sound_class }} detected in {{ trigger.event.data.flow_name }}"
          title: "AllEars Alert"
```

## MQTT Usage (Future Feature)

> **⚠️ Important**: The AllEars app does not currently support MQTT. This section describes how MQTT will work when the app adds support for it.

When the AllEars app adds MQTT support, you can use it as an alternative to webhooks:

1. Configure MQTT in Home Assistant
2. Enable MQTT in AllEars integration configuration
3. Configure AllEars app to publish to the same MQTT topic
4. The integration will listen and fire the same `allears_event`

### MQTT Message Format

The app will need to publish JSON messages to the configured topic (default: `allears/events`):

```json
{
  "flow_name": "Living Room",
  "sound_class": "dog_bark",
  "timestamp": "2025-11-08T20:15:30Z",
  "action": "triggered"
}
```

## Event Data Structure

When an AllEars event is received, Home Assistant fires an event with type `allears_event` containing:

```python
{
  "flow_name": "string",      # Name of the AllEars detection flow
  "sound_class": "string",    # Type of sound detected
  "timestamp": "string",      # ISO 8601 timestamp
  "action": "string"          # Action type
}
```

You can access these in automations using:
- `{{ trigger.event.data.flow_name }}`
- `{{ trigger.event.data.sound_class }}`
- `{{ trigger.event.data.timestamp }}`
- `{{ trigger.event.data.action }}`

## Debugging

### Enable Debug Logging

Add to your `configuration.yaml`:

```yaml
logger:
  default: info
  logs:
    custom_components.allears: debug
```

### View Logs

1. Go to Settings → System → Logs
2. Filter for "allears"
3. Check for incoming webhook data and any errors

### Test Webhook

Use curl to test the webhook:

```bash
curl -X POST http://YOUR_HOME_ASSISTANT_IP:8123/api/allears/event \
  -H "Content-Type: application/json" \
  -d '{
    "flow_name": "Test",
    "sound_class": "test_sound",
    "timestamp": "2025-11-08T19:42:15Z",
    "action": "triggered"
  }'
```

Expected response:
```json
{"status": "success", "message": "Event received"}
```

## Troubleshooting

### Webhook not receiving events

1. Check that Home Assistant is accessible from the AllEars device
2. Verify the webhook URL is correct in AllEars app
3. Check firewall settings
4. Enable debug logging to see if requests are reaching Home Assistant

### MQTT not working (Future Feature)

> **Note**: MQTT is not currently supported by the AllEars app. This troubleshooting guide is for future use.

1. Verify MQTT integration is set up in Home Assistant
2. Check that MQTT broker is running
3. Verify the topic name matches in both AllEars and Home Assistant configuration
4. Use MQTT explorer to monitor messages on the topic
5. Ensure the AllEars app has MQTT support enabled

### Events not triggering automations

1. Go to Developer Tools → Events
2. Listen for `allears_event`
3. Trigger an event from AllEars
4. Verify the event appears with correct data
5. Check automation syntax matches the event data structure

## Support

For issues, questions, or contributions:
- GitHub Issues: https://github.com/sanjeev309/allears-homeassistant/issues
- AllEars App Support: [AllEars support channel]

## License

MIT License - see LICENSE file for details

## Credits

Developed by [@sanjeev309](https://github.com/sanjeev309)

## Changelog

### Version 1.0.0
- Initial release
- Webhook support (current method for AllEars app integration)
- MQTT support (ready for when AllEars app adds MQTT functionality)
- Event-based automation triggers
- Comprehensive documentation and examples
