import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from core.waits import Waits
from pages.base.base_page import BasePage
from pages.components.cart_modal import CartModal
from pages.components.category_sidebar import CategorySidebar
from pages.components.headers_components import HeaderComponentClass
from pages.components.product.brand_sidebar import BrandSidebar
from pages.components.product.product_grid import ProductGrid
from pages.components.product.product_search import ProductSearch

logger = logging.getLogger(__name__)


class ProductsLocators:
    """Locators for the products listing page."""

    PRODUCTS_LIST = (By.CSS_SELECTOR, ".features_items")


class ProductsClass(BasePage):
    """Page object for the products listing page."""

    def __init__(self, driver: WebDriver, waits: Waits | None = None) -> None:
        """Initialize the products page.

        Args:
            driver: Selenium WebDriver instance.
            waits: Optional shared waits used by the page and all its components.
        """
        super().__init__(driver, waits=waits)
        shared = self._waits

        self.search = ProductSearch(driver, waits=shared)
        self.categories = CategorySidebar(driver, waits=shared)
        self.brands = BrandSidebar(driver, waits=shared)
        self.cart_modal = CartModal(driver, waits=shared)
        self.header_component = HeaderComponentClass(driver, waits=shared)
        self.grid = ProductGrid(driver, ProductsLocators.PRODUCTS_LIST, waits=shared)
