import logging

from pages.base_page import BasePage
from pages.components.brand_sidebar import BrandSidebar
from pages.components.cart_modal import CartModalClass
from pages.components.category_sidebar import CategorySidebar
from pages.components.headers_components import HeaderComponentClass
from pages.components.product_grid import ProductGrid
from pages.components.product_search import ProductSearch

logger = logging.getLogger(__name__)

from selenium.webdriver.common.by import By


class ProductsLocators:
    """Locators for the products listing page."""

    PRODUCTS_LIST = (By.CSS_SELECTOR, ".features_items")


class ProductsClass(BasePage):
    """Page object for the products listing page."""

    def __init__(self, driver) -> None:
        """Initialize the products page.

        Args:
            driver: Selenium WebDriver instance used to interact with
                the products page.
        """
        super().__init__(driver)
        self.search = ProductSearch(driver)
        self.categories = CategorySidebar(driver)
        self.brands = BrandSidebar(driver)
        self.cart_modal = CartModalClass(driver)
        self.header_component = HeaderComponentClass(driver)
        self.grid = ProductGrid(driver, ProductsLocators.PRODUCTS_LIST)
