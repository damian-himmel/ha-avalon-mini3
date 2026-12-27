# Changelog

All notable changes to this project are documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.3] - 2026-12-27

### Added

- Spanish and French translations.
- European Portuguese translation, contributed by Hollywoodchaos ([#1](https://github.com/damian-himmel/ha-avalon-mini3/issues/1)).
- `Makefile` with `make test` (format check, lint, tests) in a local virtual environment.

### Changed

- The state is refreshed right after every command instead of up to 10 seconds later.
- The README is available in English only and describes setup, usage and limits in more detail.

### Fixed

- The miner wakes up and goes to standby right away. Both used to be delayed by a minute, and every further attempt started the minute again, so the work mode seemed to jump back.
- The power sensor shows the measured power. It used to show the configured target, 750 W even in standby.
- Changing the work mode shortly after standby could leave the miner asleep. The miner is now asked for its current state first.
- If another miner answers at the stored address, the entities become unavailable instead of showing and controlling the wrong device.
- The device page shows the new firmware version after an update without a reload.

## [0.1.2] - 2026-11-02

### Changed

- Requires Home Assistant 2026.3.

## [0.1.1] - 2026-10-27

### Changed

- The Avalon Mini logo is the brand icon.

## [0.1.0] - 2026-10-27

### Added

- Avalon Mini3 integration: work mode, display, restart, sensors and diagnostics over the local CGMiner API.
- Brand icon.

[Unreleased]: https://github.com/damian-himmel/ha-avalon-mini3/compare/v0.1.3...HEAD
[0.1.3]: https://github.com/damian-himmel/ha-avalon-mini3/compare/v0.1.2...v0.1.3
[0.1.2]: https://github.com/damian-himmel/ha-avalon-mini3/compare/v0.1.1...v0.1.2
[0.1.1]: https://github.com/damian-himmel/ha-avalon-mini3/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/damian-himmel/ha-avalon-mini3/releases/tag/v0.1.0
