# AllEars Integration - Installation Guide

## Quick Start Guide

This guide will walk you through setting up the AllEars integration in Home Assistant.

## Prerequisites

- Home Assistant 2023.1.0 or newer
- AllEars Android app installed on your device
- Network connectivity between your Android device and Home Assistant

## Step-by-Step Installation

### 1. Install the Integration

#### Option A: HACS Installation (Recommended)

1. Open Home Assistant
2. Navigate to HACS → Integrations
3. Click the menu (⋮) in the top right
4. Select "Custom repositories"
5. Add repository: `https://github.com/sanjeev309/allears-homeassistant`
6. Category: Integration
7. Click "Add"
8. Search for "AllEars" in HACS
9. Click "Download"
10. Restart Home Assistant

#### Option B: Manual Installation

1. Download or clone this repository
2. Copy the `custom_components/allears` folder to your Home Assistant `config/custom_components/` directory
   ```bash
   cp -r custom_components/allears /config/custom_components/
   ```
3. Restart Home Assistant

### 2. Configure the Integration

Add to your `configuration.yaml`:

```yaml
allears:
```

That's all you need! The integration will automatically enable the webhook endpoint, which is the **only method currently supported by the AllEars app**.

> **Note**: MQTT support is built-in for future use, but the AllEars app does not currently support MQTT. Use webhooks for now.

### 3. Restart Home Assistant

After adding the configuration, restart Home Assistant:
- Settings → System → Restart

### 4. Verify Installation

Check the Home Assistant logs for successful startup:

1. Go to Settings → System → Logs
2. Search for "allears"
3. You should see: `INFO (MainThread) [custom_components.allears] Setting up AllEars integration`
4. And: `INFO (MainThread) [custom_components.allears] AllEars webhook registered successfully`

### 5. Find Your Webhook URL

Your webhook URL will be:

```
http://YOUR_HOME_ASSISTANT_IP:8123/api/allears/event
```

Replace `YOUR_HOME_ASSISTANT_IP` with your actual Home Assistant IP address.

**Examples:**
- Local: `http://192.168.1.100:8123/api/allears/event`
- With SSL: `https://homeassistant.local:8123/api/allears/event`
- Nabu Casa: `https://XXXXX.ui.nabu.casa/api/allears/event`

### 6. Configure AllEars App

1. Open the AllEars app on your Android device
2. Navigate to Settings or Integration settings
3. Enter your webhook URL: `http://YOUR_HOME_ASSISTANT_IP:8123/api/allears/event`
4. Save the configuration

### 7. Test the Connection

#### Option 1: Test with curl

```bash
curl -X POST http://YOUR_HOME_ASSISTANT_IP:8123/api/allears/event \
  -H "Content-Type: application/json" \
  -d '{
    "flow_name": "Test Flow",
    "sound_class": "test_sound",
    "timestamp": "2025-11-08T19:42:15Z",
    "action": "triggered"
  }'
```

Expected response:
```json
{"status": "success", "message": "Event received"}
```

#### Option 2: Test with Developer Tools

1. Go to Developer Tools → Events
2. Listen to event type: `allears_event`
3. Trigger a sound detection in AllEars app
4. You should see the event appear in Home Assistant

### 8. Create Your First Automation

Copy an example from `examples/automations.yaml` or create your own:

```yaml
automation:
  - alias: "Test AllEars"
    trigger:
      platform: event
      event_type: allears_event
    action:
      - service: notify.mobile_app
        data:
          message: "AllEars detected: {{ trigger.event.data.sound_class }}"
```

## Troubleshooting

### Webhook Not Receiving Events

1. **Check Home Assistant is accessible**
   - Can you access Home Assistant UI from your phone?
   - Try: `http://YOUR_HOME_ASSISTANT_IP:8123`

2. **Verify webhook URL**
   - Must include `/api/allears/event`
   - Use IP address, not `localhost`

3. **Check firewall**
   - Port 8123 must be open
   - Allow traffic from your local network

4. **Enable debug logging**
   ```yaml
   logger:
     default: info
     logs:
       custom_components.allears: debug
   ```

### Integration Not Loading

1. **Check configuration syntax**
   - Go to Developer Tools → YAML → Check Configuration
   - Fix any YAML errors

2. **Check logs**
   - Look for Python errors in logs
   - Settings → System → Logs

3. **Verify file permissions**
   ```bash
   chmod -R 755 /config/custom_components/allears
   ```

### Events Not Triggering Automations

1. **Test event reception**
   - Developer Tools → Events
   - Listen for `allears_event`
   - Trigger from AllEars app

2. **Check automation syntax**
   - Event type must be: `allears_event`
   - Event data fields are case-sensitive

3. **Verify automation is enabled**
   - Settings → Automations & Scenes
   - Check if automation is toggled on

## Optional: MQTT Setup (Future Feature)

> **⚠️ Important**: The AllEars app does not currently support MQTT. This section is for future use when the app adds MQTT functionality. For now, **use webhooks only**.

When the AllEars app adds MQTT support in the future, you can set it up like this:

### 1. Install MQTT Integration

1. Settings → Devices & Services
2. Add Integration → MQTT
3. Configure your MQTT broker

### 2. Enable MQTT in AllEars

Update `configuration.yaml`:

```yaml
allears:
  webhook_enabled: true
  mqtt_enabled: true
  mqtt_topic: allears/events
```

### 3. Configure AllEars App

When available, configure the AllEars app to publish to the same MQTT topic.

## Network Configuration

### Local Network Access

If both devices are on the same network:
- Use local IP: `http://192.168.1.100:8123/api/allears/event`

### Remote Access

#### Option 1: Nabu Casa (Easiest)
- Subscribe to Home Assistant Cloud
- Use: `https://XXXXX.ui.nabu.casa/api/allears/event`

#### Option 2: DuckDNS + Let's Encrypt
- Set up DuckDNS
- Configure SSL
- Use: `https://yourdomain.duckdns.org/api/allears/event`

#### Option 3: VPN
- Set up WireGuard or similar
- Connect phone to VPN
- Use local IP over VPN

## Security Considerations

1. **Authentication**: The webhook does not require authentication by default
   - Recommended: Use Home Assistant authentication or restrict by IP
   - For remote access, use SSL (HTTPS)

2. **Network Security**
   - Keep Home Assistant updated
   - Use strong passwords
   - Enable two-factor authentication

3. **Firewall Rules**
   - Only expose necessary ports
   - Consider using a VPN for remote access

## Next Steps

Once installed and working:

1. Explore example automations in `examples/automations.yaml`
2. Customize automations for your needs
3. Set up notifications
4. Create complex automation flows
5. Monitor events in the logbook

## Getting Help

- Documentation: [README.md](README.md)
- Issues: https://github.com/sanjeev309/allears-homeassistant/issues
- Home Assistant Community: https://community.home-assistant.io/

## Success!

You should now have AllEars integrated with Home Assistant! Every sound event detected by AllEars will trigger the `allears_event` in Home Assistant, allowing you to create powerful automations.
