"""Explicit waits about the browser page itself: URL and frames."""
from selenium.webdriver.support import expected_conditions as EC

from core.alias import Locator
from core.waits.base_wait import BaseWait


class PageWaits(BaseWait):
    """Page-level waits. Note ``wait_for_frame_and_switch`` changes driver context."""

    def wait_for_frame_and_switch(self, locator: Locator, timeout: float | None = None) -> bool:
        """Waits for a frame/iframe to be available and switches the driver to it."""
        return self._until(
            EC.frame_to_be_available_and_switch_to_it(locator), timeout, f"Frame {locator}"
        )

    def wait_for_url_to_be(self, url: str, timeout: float | None = None) -> bool:
        """Waits for the current URL to exactly match ``url``."""
        return self._until(EC.url_to_be(url), timeout, f"URL equal to {url!r}")

    def wait_for_url_contains(self, partial_url: str, timeout: float | None = None) -> bool:
        """Waits for the current URL to contain ``partial_url``."""
        return self._until(EC.url_contains(partial_url), timeout, f"URL containing {partial_url!r}")
