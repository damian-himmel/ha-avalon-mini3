"""Polling coordinator for the Avalon Mini3."""

from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .api import AvalonData, AvalonError, AvalonMini3Client
from .const import DOMAIN, LOGGER, SCAN_INTERVAL

type AvalonConfigEntry = ConfigEntry[AvalonCoordinator]


class AvalonCoordinator(DataUpdateCoordinator[AvalonData]):
    """Fetches a snapshot from the miner every SCAN_INTERVAL."""

    config_entry: AvalonConfigEntry

    def __init__(
        self, hass: HomeAssistant, entry: AvalonConfigEntry, client: AvalonMini3Client
    ) -> None:
        super().__init__(
            hass,
            LOGGER,
            config_entry=entry,
            name=DOMAIN,
            update_interval=SCAN_INTERVAL,
        )
        self.client = client

    async def _async_update_data(self) -> AvalonData:
        try:
            data = await self.client.async_get_data()
        except AvalonError as err:
            raise UpdateFailed(str(err)) from err

        # After an IP change another miner may answer at the stored address.
        if dr.format_mac(data.version.get("MAC", "")) != self.config_entry.unique_id:
            raise UpdateFailed(f"A different miner answers at {self.client.host}")

        self._update_firmware_version(data.version.get("LVERSION"))
        return data

    def _update_firmware_version(self, version: str | None) -> None:
        """Keep the device page current when the miner updates its firmware."""
        if not version:
            return
        registry = dr.async_get(self.hass)
        for device in dr.async_entries_for_config_entry(registry, self.config_entry.entry_id):
            if device.sw_version != version:
                registry.async_update_device(device.id, sw_version=version)
