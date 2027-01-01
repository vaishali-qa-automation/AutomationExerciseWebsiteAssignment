import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement

from core.waits import Waits
from pages.base.base_component import BaseComponent
from pages.product_view import ProductViewPage

logger = logging.getLogger(__name__)


class ProductTileLocators:
    """Locators relative to a single product tile."""

    NAME = (By.CSS_SELECTOR, ".productinfo p")
    PRICE = (By.CSS_SELECTOR, ".productinfo h2")
    PRODUCT_LINK = (By.CSS_SELECTOR, ".productinfo a")
    ADD_TO_CART = (By.CSS_SELECTOR, ".add-to-cart")
    VIEW_PRODUCT = (By.CSS_SELECTOR, ".choose a")


class ProductTile(BaseComponent):
    """A single product tile. All lookups happen inside that tile."""

    def __init__(
        self,
        driver: WebDriver,
        product_tile_element: WebElement,
        waits: Waits | None = None,
    ) -> None:
        """Initialize a product tile.

        A tile is one of many identical elements, so it is identified by its
        WebElement rather than a locator. Get tiles from ProductGrid and use
        them right away; do not keep one across page updates.

        Args:
            driver: Selenium WebDriver instance.
            product_tile_element: WebElement representing the product tile.
            waits: Optional shared waits.
        """
        super().__init__(driver, root=product_tile_element, waits=waits)
        self.product_tile_element = product_tile_element

    @property
    def price(self) -> int:
        """Product price as an integer."""
        return int(self.text_of(ProductTileLocators.PRICE).replace("Rs.", "").strip())

    @property
    def name(self) -> str:
        """Product name displayed on the tile."""
        return self.text_of(ProductTileLocators.NAME).strip()

    @property
    def id(self) -> int | None:
        """Product ID, or None if the ID is unavailable."""
        link = self.find(ProductTileLocators.PRODUCT_LINK)
        product_id = link.get_attribute("data-product-id")
        return int(product_id) if product_id else None

    def add_to_cart(self) -> None:
        """Click Add to Cart on this tile."""
        logger.info("Adding product to cart: %s.", self.name)
        self.click(ProductTileLocators.ADD_TO_CART)

    def view_product(self) -> ProductViewPage:
        """Open the product details page for this tile."""
        logger.info("Opening product details for %s.", self.name)
        self.click(ProductTileLocators.VIEW_PRODUCT)
        self._waits.page.wait_for_url_contains("/product_details/")
        return ProductViewPage(self._driver, waits=self._waits)
