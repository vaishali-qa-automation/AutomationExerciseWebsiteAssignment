import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement

from pages.base_page import BasePage
from pages.product_view import ProductViewPage

logger = logging.getLogger(__name__)


class ProductTileLocators:
    """Locators relative to a single product tile."""

    NAME = (By.CSS_SELECTOR, ".productinfo p")
    PRICE = (By.CSS_SELECTOR, ".productinfo h2")
    PRODUCT_LINK = (By.CSS_SELECTOR, ".productinfo a")
    ADD_TO_CART = (By.CSS_SELECTOR, ".add-to-cart")
    VIEW_PRODUCT = (By.CSS_SELECTOR, ".choose a")


class ProductTile(BasePage):
    """Representation of a single product tile on the products page."""

    def __init__(self, driver: WebDriver, product_tile_element: WebElement) -> None:
        """Initialize a product tile.

        Args:
            product_tile_element: WebElement representing the product tile.
        """
        super().__init__(driver)
        self.product_tile_element = product_tile_element

    @property
    def price(self) -> int:
        """Return the product price.

        Returns:
            Product price as an integer.
        """
        price_element = self.locate_child_element(
            self.product_tile_element, ProductTileLocators.PRICE
        )

        return int(
            price_element.text.replace("Rs.", "").strip()
        )

    @property
    def name(self) -> str:
        """Return the product name.

        Returns:
            Product name displayed on the product tile.
        """
        name_element = self.locate_child_element(
            self.product_tile_element, ProductTileLocators.NAME
        )

        return name_element.text.strip()

    @property
    def id(self) -> int | None:
        """Return the product ID.

        Returns:
            Product ID as an integer, or None if the ID is unavailable.
        """
        product_id_element = self.locate_child_element(
            self.product_tile_element, ProductTileLocators.PRODUCT_LINK
        )
        product_id = product_id_element.get_attribute(
            "data-product-id"
        )

        return int(product_id) if product_id else None

    def add_to_cart(self):
        """Return the Add to Cart button element.

        Returns:
            WebElement representing the Add to Cart button.
        """
        add_to_cart_btn = self.locate_child_element(
            self.product_tile_element,
            ProductTileLocators.ADD_TO_CART
        )
        logger.info(
            f"Adding product to cart name is {self.name}."
        )
        self.click_element(add_to_cart_btn)

    def view_product(self):
        """Return the View Product button element.

        Returns:
            WebElement representing the View Product link.
        """
        view_product_btn = self.locate_child_element(
            self.product_tile_element, ProductTileLocators.VIEW_PRODUCT
        )

        logger.info(
            f"Opening product details for {self.name}."

        )
        self.click_element(view_product_btn)
        self.wait.wait_for_url_contains("/product_details/")

        return ProductViewPage(self.driver)

