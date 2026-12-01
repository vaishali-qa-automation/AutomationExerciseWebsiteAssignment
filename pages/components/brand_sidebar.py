import logging

from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utilities.alias import Locator  # shared alias

logger = logging.getLogger(__name__)


class BrandLocators:
    BRAND_PANEL = (By.CSS_SELECTOR, ".brands_products")
    BRAND_LINKS = (By.CSS_SELECTOR, ".brands_products .brands-name a")

    @staticmethod
    def brand_link(brand_name: str) -> Locator:
        """Exact-match locator for a brand link inside the brand panel."""
        escaped = brand_name.replace("\\", "\\\\").replace('"', '\\"')
        return (
            By.CSS_SELECTOR,
            f'.brands_products .brands-name a[href="/brand_products/{escaped}"]',
        )


class BrandSidebar(BasePage):
    """Brand filter panel on the products page."""

    def is_visible(self) -> bool:
        return self.wait.is_element_visible(BrandLocators.BRAND_PANEL)

    def select(self, brand_name: str) -> None:
        """Filter products by brand (exact, case-sensitive name).

        Raises:
            ValueError: If the brand name is empty.
        """
        name = (brand_name or "").strip()
        if not name:
            raise ValueError("Brand name cannot be empty.")

        logger.info(f"Selecting product brand: {name}")

        link = self.locate_element(BrandLocators.brand_link(name))

        # The browser has already resolved and encoded this URL, so it
        # matches current_url exactly (handles spaces and '&').
        expected_url = link.get_attribute("href")

        self.click_element(link)
        self.wait.wait_for_url_contains(expected_url)

        logger.info(f"Navigated to brand: {name}")