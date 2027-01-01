import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from core.waits import Waits
from pages.base.base_component import BaseComponent

logger = logging.getLogger(__name__)


class CheckoutModalLocator:
    """Locators for the checkout modal shown to guests who try to check out.

    Child locators are relative to the modal root.
    """

    MODAL = (By.ID, "checkoutModal")  # component root
    TITLE = (By.CSS_SELECTOR, ".modal-title")
    MESSAGE = (By.CSS_SELECTOR, ".modal-body p.text-center:first-of-type")
    REGISTER_LOGIN_LINK = (By.CSS_SELECTOR, ".modal-body a[href='/login']")
    CONTINUE_ON_CART = (By.CSS_SELECTOR, ".close-checkout-modal")


class CheckoutModalClass(BaseComponent):
    """Component representing the checkout modal (login/register prompt)."""

    def __init__(self, driver: WebDriver, waits: Waits | None = None) -> None:
        super().__init__(driver, root=CheckoutModalLocator.MODAL, waits=waits)

    def is_open(self) -> bool:
        """True if the checkout modal is visible."""
        is_open = self.is_root_visible()
        logger.info("Checkout modal is %s.", "visible" if is_open else "not visible")
        return is_open

    def get_title(self) -> str:
        """Title displayed in the checkout modal."""
        return self.text_of(CheckoutModalLocator.TITLE)

    def get_message(self) -> str:
        """Message prompting the user to register or log in."""
        return self.text_of(CheckoutModalLocator.MESSAGE)

    def click_register_login(self) -> None:
        """Navigate to the login/register page from the checkout modal."""
        self.click(CheckoutModalLocator.REGISTER_LOGIN_LINK)
        self._waits.page.wait_for_url_contains("/login")

        logger.info("Navigated to the login page from the checkout modal.")

    def continue_on_cart(self) -> None:
        """Close the modal and stay on the cart page."""
        self.click(CheckoutModalLocator.CONTINUE_ON_CART)
        self._waits.element.wait_for_invisibility(CheckoutModalLocator.MODAL)

        logger.info("Closed the checkout modal and continued on the cart.")
