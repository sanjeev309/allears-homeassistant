# Contributing to AllEars Home Assistant Integration

Thank you for your interest in contributing to the AllEars integration!

## Development Setup

### Prerequisites

- Python 3.11 or newer
- Home Assistant development environment
- Git

### Local Development

1. Clone the repository:
   ```bash
   git clone https://github.com/sanjeev309/allears-homeassistant.git
   cd allears-homeassistant
   ```

2. Set up Home Assistant development environment following [official docs](https://developers.home-assistant.io/docs/development_environment)

3. Link this integration to your Home Assistant config:
   ```bash
   ln -s $(pwd)/custom_components/allears /path/to/homeassistant/config/custom_components/
   ```

4. Restart Home Assistant to load the integration

## Project Structure

```
allears-homeassistant/
├── custom_components/allears/
│   ├── __init__.py          # Main integration setup
│   ├── manifest.json        # Integration metadata
│   ├── const.py             # Constants and configuration schema
│   ├── webhook.py           # Webhook handler
│   └── mqtt_listener.py     # MQTT listener
├── examples/
│   ├── automations.yaml     # Example automations
│   └── configuration.yaml   # Example configuration
├── README.md                # Main documentation
├── INSTALLATION.md          # Installation guide
├── CONTRIBUTING.md          # This file
├── LICENSE                  # MIT License
└── hacs.json               # HACS metadata
```

## Code Style

- Follow PEP 8 style guidelines
- Use type hints where possible
- Add docstrings to all functions and classes
- Keep functions small and focused

## Testing

### Manual Testing

1. Use the test script:
   ```bash
   ./test_webhook.sh YOUR_HA_IP
   ```

2. Check logs in Home Assistant:
   - Settings → System → Logs
   - Filter for "allears"

3. Test automations:
   - Create test automations
   - Trigger events via webhook
   - Verify automations execute correctly

### Test Event Payload

```json
{
  "flow_name": "Test Flow",
  "sound_class": "test_sound",
  "timestamp": "2025-11-08T19:42:15Z",
  "action": "triggered"
}
```

## Adding New Features

### Adding a New Sound Class

Sound classes are defined by the AllEars app, not this integration. The integration is agnostic to sound class types and passes them through as-is.

### Adding New Configuration Options

1. Update `const.py` with new constants
2. Update `CONFIG_SCHEMA` in `const.py`
3. Update `__init__.py` to handle new options
4. Update documentation in `README.md`
5. Update examples

### Adding New Event Data Fields

The integration currently passes all received JSON fields to Home Assistant events. Additional fields will automatically be available in automations.

## Submitting Changes

1. Fork the repository
2. Create a feature branch:
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. Make your changes
4. Test thoroughly
5. Commit with clear messages:
   ```bash
   git commit -m "Add feature: description"
   ```

6. Push to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```

7. Open a Pull Request with:
   - Clear description of changes
   - Why the change is needed
   - How you tested it

## Reporting Issues

When reporting issues, please include:

1. Home Assistant version
2. AllEars integration version
3. Relevant configuration (remove sensitive data)
4. Complete error logs
5. Steps to reproduce

## Feature Requests

Feature requests are welcome! Please:

1. Check existing issues first
2. Describe the use case
3. Explain why it would be useful
4. Suggest implementation if possible

## Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Help others learn and grow
- Focus on what's best for the community

## Questions?

- Open an issue for questions
- Check existing documentation
- Review closed issues for similar questions

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Recognition

Contributors will be recognized in the project README and release notes.

Thank you for contributing to AllEars!
