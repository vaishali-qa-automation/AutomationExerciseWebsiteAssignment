import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from core.alias import Locator
from core.waits import Waits
from pages.base.base_component import BaseComponent

logger = logging.getLogger(__name__)


class BrandLocators:
    BRAND_PANEL = (By.CSS_SELECTOR, ".brands_products")  # component root
    BRAND_LINKS = (By.CSS_SELECTOR, ".brands-name a")    # relative to the root

    @staticmethod
    def brand_link(brand_name: str) -> Locator:
        """Exact-match locator for a brand link, relative to the brand panel."""
        escaped = brand_name.replace("\\", "\\\\").replace('"', '\\"')
        return (
            By.CSS_SELECTOR,
            f'.brands-name a[href="/brand_products/{escaped}"]',
        )


class BrandSidebar(BaseComponent):
    """Brand filter panel (home and products pages).

    Visibility check: ``is_root_visible()``.
    """

    def __init__(self, driver: WebDriver, waits: Waits | None = None) -> None:
        super().__init__(driver, root=BrandLocators.BRAND_PANEL, waits=waits)

    def select(self, brand_name: str) -> None:
        """Filter products by brand (exact, case-sensitive name).

        Raises:
            ValueError: If the brand name is empty.
        """
        name = (brand_name or "").strip()
        if not name:
            raise ValueError("Brand name cannot be empty.")

        logger.info("Selecting product brand: %s", name)

        link_locator = BrandLocators.brand_link(name)

        # The browser has already resolved and encoded this URL, so it
        # matches current_url exactly (handles spaces and '&').
        expected_url = self.find(link_locator).get_attribute("href")

        self.click(link_locator)
        self._waits.page.wait_for_url_contains(expected_url)

        logger.info("Navigated to brand: %s", name)
