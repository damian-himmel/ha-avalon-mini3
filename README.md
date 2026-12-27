# Avalon Mini3 for Home Assistant

Control and monitor the Canaan Avalon Mini3, a bitcoin miner that doubles as a space heater, from Home Assistant without a cloud or an account.

[Changelog](CHANGELOG.md) · [Report a bug](https://github.com/damian-himmel/ha-avalon-mini3/issues)

[![CI](https://github.com/damian-himmel/ha-avalon-mini3/actions/workflows/validate.yml/badge.svg)](https://github.com/damian-himmel/ha-avalon-mini3/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/damian-himmel/ha-avalon-mini3?style=flat)](https://github.com/damian-himmel/ha-avalon-mini3/releases)
[![License](https://img.shields.io/github/license/damian-himmel/ha-avalon-mini3?style=flat)](LICENSE)

**Status:** beta – runs in my own Home Assistant, details may still change before 1.0.

## Why

The Avalon Mini3 heats a room while it mines, so it belongs in the same automations as the rest of the heating.
This integration talks directly to the miner's CGMiner API on TCP port 4028, so everything stays in the local network.
The miner is identified by its MAC address: entities and history survive a change of its IP address.

## Quick start

Requires Home Assistant 2026.3 or later.

1. Go to *Settings → Marketplace*, choose *Add from link* and enter `https://github.com/damian-himmel/ha-avalon-mini3`. Home Assistant asks you to connect a GitHub account if you have not done so yet.
2. Open **Avalon Mini3** in the list and install it. Restart Home Assistant if it asks you to.
3. Reserve a fixed IP address for the miner in your router.
4. Go to *Settings → Devices & services → Add integration → Avalon Mini3* and enter that address.

The [Marketplace](https://www.home-assistant.io/integrations/marketplace/) is part of Home Assistant since 2026.11 and replaces HACS; an installation made with HACS is carried over. On 2026.3 to 2026.10, use [HACS](https://hacs.xyz/) for the first two steps: open its menu, choose *Custom repositories*, add the same address with the type *Integration*, install **Avalon Mini3** and restart.

To install by hand, copy `custom_components/avalon_mini3` into the `custom_components` folder of your Home Assistant configuration, restart and continue with step 3.

## Usage

This automation starts heating in eco mode at six in the morning. If the miner is in standby, it is woken up first.

```yaml
alias: Heat with the Avalon Mini3 in the morning
triggers:
  - trigger: time
    at: "06:00:00"
actions:
  - action: select.select_option
    target:
      entity_id: select.avalon_mini3_work_mode
    data:
      option: heater_eco
```

The options are `standby`, `heater_eco`, `heater_super`, `mining` and `night`. Entity IDs depend on the language of your Home Assistant; the device page shows yours.

| Type | Entities |
| --- | --- |
| Select | Work mode |
| Switch | Display |
| Button | Restart |
| Sensors | Power, current and average hashrate, temperatures (inlet, outlet, hashboard, chips), fan speed and duty, pool, accepted and rejected shares, best share, found blocks, network difficulty |
| Diagnostic sensors | Uptime, system status, hardware errors, pool ping, chip frequency (disabled by default) |
| Binary sensor | Pool connected |

The integration is available in English, German, Spanish, French and European Portuguese and follows the language of Home Assistant.

If the miner gets a new IP address, choose *Reconfigure* or add it again.

## Limits

- Only the Avalon Mini3 is supported; setup rejects other models. Tested with firmware `25022401_cb28ba7`.
- The miner is not discovered automatically, and pools cannot be configured from Home Assistant.
- Values are polled every 15 seconds. After a command it takes about two seconds until the miner reports the new state, waking from standby takes up to ten.
- There is a power sensor in watts but no energy sensor in kWh. For the energy dashboard, add an *Integral* helper.

## Development

```bash
make test   # format check, lint, tests
```

This needs [uv](https://docs.astral.sh/uv/), which creates a virtual environment with Python 3.14. To try a change, copy `custom_components/avalon_mini3` into a Home Assistant configuration and restart it.

## Contributing

Bug reports, translations, documentation fixes and ideas are as welcome as code.
For a bug report, please attach the diagnostics file from the device page. The MAC address and the pool user are removed from it, but it still contains the local address of the miner and the pool URL.

## Credits

The structure was inspired by [avalon_nano3s](https://github.com/jinx-22/avalon_nano3s) by jinx-22.

Avalon and the Avalon logo are trademarks of Canaan Inc. This project is not affiliated with or endorsed by Canaan.

## License

[MIT](LICENSE) © Damian Himmel

---

Built by [Damian Himmel](https://himmel.blog)
