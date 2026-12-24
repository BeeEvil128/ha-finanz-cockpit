"""Give the AI task access to a receipt photo. Nothing is listed in the media browser."""

from __future__ import annotations

from homeassistant.components.media_player import BrowseError
from homeassistant.components.media_source import (
    BrowseMediaSource,
    MediaSource,
    MediaSourceItem,
    PlayMedia,
    Unresolvable,
)
from homeassistant.core import HomeAssistant

from .const import DOMAIN
from .manager import FILE_TYPES, get_manager


async def async_get_media_source(hass: HomeAssistant) -> FinanzMediaSource:
    """Set up the media source."""
    return FinanzMediaSource(hass)


class FinanzMediaSource(MediaSource):
    """Resolve receipt photos by their random name."""

    name = "Finanz-Cockpit"

    def __init__(self, hass: HomeAssistant) -> None:
        """Initialize."""
        super().__init__(DOMAIN)
        self.hass = hass

    async def async_resolve_media(self, item: MediaSourceItem) -> PlayMedia:
        """Return the local file."""
        manager = get_manager(self.hass)
        path = manager.file_path(item.identifier) if manager else None
        if path is None or not await self.hass.async_add_executor_job(path.is_file):
            raise Unresolvable("Unknown receipt")
        return PlayMedia(f"/api/{DOMAIN}/file/{path.name}", FILE_TYPES[path.suffix[1:]], path=path)

    async def async_browse_media(self, item: MediaSourceItem) -> BrowseMediaSource:
        """Receipts are private, so there is nothing to browse."""
        raise BrowseError("Receipts are only shown in Finanz-Cockpit")
