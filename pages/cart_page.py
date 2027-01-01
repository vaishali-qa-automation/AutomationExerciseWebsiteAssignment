import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from core.waits import Waits
from pages.base.base_page import BasePage
from pages.components.cart_product import CartProduct
from pages.components.checkout_modal import CheckoutModalClass
from pages.components.headers_components import HeaderComponentClass

logger = logging.getLogger(__name__)


class CartPageLocator:
    """Locators for elements on the shopping cart page.

    The checkout modal's locators live in CheckoutModalLocator, and the
    per-row locators in CartProductLocators.
    """

    CART_INFO_TABLE = (By.ID, "cart_info_table")
    # Page-level on purpose: when the cart is empty the table is gone, and
    # counting rows must return 0 instead of waiting for a table.
    CART_PRODUCT_ROWS = (By.CSS_SELECTOR, "#cart_info_table tbody tr[id^='product-']")
    PROCEED_TO_CHECKOUT = (By.CSS_SELECTOR, "a.check_out")
    EMPTY_CART = (By.ID, "empty_cart")


class CartPageClass(BasePage):
    """Page object for the shopping cart page."""

    CART_URL = "https://www.automationexercise.com/view_cart"

    def __init__(self, driver: WebDriver, waits: Waits | None = None) -> None:
        """Initialize the cart page.

        Args:
            driver: Selenium WebDriver instance.
            waits: Optional shared waits used by the page and its components.
        """
        super().__init__(driver, waits=waits)
        shared = self._waits

        self.header_component = HeaderComponentClass(driver, waits=shared)
        # Shown instead of navigating when a guest proceeds to checkout.
        self.checkout_modal = CheckoutModalClass(driver, waits=shared)

    def get_product_count(self) -> int:
        """Number of product rows currently in the cart (0 when empty)."""
        count = self.count(CartPageLocator.CART_PRODUCT_ROWS)
        logger.info("Number of products in cart: %s", count)
        return count

    def get_product(self, product_index: int = 0) -> CartProduct:
        """Cart product at ``product_index`` (zero-based).

        Raises:
            IndexError: If the index is outside the available range.
        """
        rows = self.elements(CartPageLocator.CART_PRODUCT_ROWS)
        logger.info("Getting product at cart index %s", product_index)
        return CartProduct.at(self._driver, rows, product_index, waits=self._waits)

    def get_product_info(self, product_index: int = 0) -> dict:
        """Id, name, category, price, quantity and total of a cart product."""
        product = self.get_product(product_index)

        product_info = {
            "id": product.product_id,
            "name": product.name,
            "category": product.category,
            "price": product.price,
            "quantity": product.quantity,
            "total": product.total,
        }

        logger.info("Retrieved cart product information: %s", product_info)
        return product_info

    def remove_product(self, product_index: int = 0) -> None:
        """Remove a product from the cart.

        Raises:
            IndexError: If the index is outside the available range.
        """
        product = self.get_product(product_index)

        logger.info(
            "Removing product '%s' with ID '%s' from cart.", product.name, product.product_id
        )
        product.remove()

    def proceed_to_checkout(self) -> None:
        """Click Proceed To Checkout.

        If the user is not logged in, the site shows the checkout modal
        (``self.checkout_modal``) instead of navigating.
        """
        logger.info("Attempting to proceed to checkout.")
        self.click(CartPageLocator.PROCEED_TO_CHECKOUT)

    def is_cart_empty(self) -> bool:
        """True if the empty-cart message is displayed."""
        is_empty = self.is_visible(CartPageLocator.EMPTY_CART)
        logger.info(
            "Shopping cart is empty." if is_empty else "Shopping cart contains one or more products."
        )
        return is_empty
