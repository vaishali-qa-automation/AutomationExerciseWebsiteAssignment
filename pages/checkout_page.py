import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from core.waits import Waits
from pages.base.base_page import BasePage
from pages.components.address_block import AddressBlock
from pages.components.order_review import OrderReview

logger = logging.getLogger(__name__)


class CheckoutPageLocator:
    """Locators for elements on the checkout page."""

    CHECKOUT_INFO = (By.CSS_SELECTOR, "[data-qa='checkout-info']")

    DELIVERY_ADDRESS = (By.ID, "address_delivery")
    BILLING_ADDRESS = (By.ID, "address_invoice")

    ORDER_MESSAGE = (By.NAME, "message")
    PLACE_ORDER = (By.CSS_SELECTOR, "a.check_out")


class CheckoutPageClass(BasePage):
    """Page object for the checkout page."""

    CHECKOUT_URL = "https://www.automationexercise.com/checkout"

    def __init__(self, driver: WebDriver, waits: Waits | None = None) -> None:
        super().__init__(driver, waits=waits)
        shared = self._waits

        self.delivery_address = AddressBlock(driver, CheckoutPageLocator.DELIVERY_ADDRESS, waits=shared)
        self.billing_address = AddressBlock(driver, CheckoutPageLocator.BILLING_ADDRESS, waits=shared)
        self.order_review = OrderReview(driver, waits=shared)

    def get_delivery_address(self) -> dict:
        """Delivery address details shown on the checkout page."""
        data = self.delivery_address.details()
        logger.info("Retrieved delivery address: %s", data)
        return data

    def get_billing_address(self) -> dict:
        """Billing address details shown on the checkout page."""
        data = self.billing_address.details()
        logger.info("Retrieved billing address: %s", data)
        return data

    def get_order_product_count(self) -> int:
        """Number of products listed in the order review."""
        count = self.order_review.product_count()
        logger.info("Number of products in checkout order: %s", count)
        return count

    def get_order_total(self) -> int:
        """Total amount displayed for the order."""
        total = self.order_review.total()
        logger.info("Checkout order total amount: %s", total)
        return total

    def enter_order_comment(self, comment: str) -> None:
        """Enter a comment for the order."""
        logger.info("Entering order comment: '%s'", comment)
        self.type_text(CheckoutPageLocator.ORDER_MESSAGE, comment)

    def place_order(self) -> None:
        """Place the order and wait for the payment page."""
        logger.info("Clicking Place Order.")
        self.click(CheckoutPageLocator.PLACE_ORDER)
        self.wait_for_url_contains("/payment")
        logger.info("Successfully navigated to the payment page.")

    def is_checkout_page_visible(self) -> bool:
        """True if the checkout page is open."""
        return self.is_visible(CheckoutPageLocator.CHECKOUT_INFO)
