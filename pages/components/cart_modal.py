import logging

from selenium.webdriver.common.by import By

from core.waits import Waits
from pages.base.base_component import BaseComponent

logger = logging.getLogger(__name__)


class CartModalLocator:
    """Locators for the add-to-cart confirmation modal.

    Child locators are relative to the modal root, so the ``#cartModal``
    prefix is no longer repeated.
    """

    MODAL = (By.ID, "cartModal")  # the component root
    TITLE = (By.CSS_SELECTOR, ".modal-title")
    MESSAGE = (By.CSS_SELECTOR, ".modal-body p.text-center:first-child")
    VIEW_CART = (By.CSS_SELECTOR, "a[href='/view_cart']")
    CONTINUE_SHOPPING = (By.CSS_SELECTOR, ".close-modal")


class CartModal(BaseComponent):
    """Component representing the add-to-cart confirmation modal."""

    def __init__(self, driver, waits: Waits | None = None) -> None:
        super().__init__(driver, root=CartModalLocator.MODAL, waits=waits)

    def is_open(self) -> bool:
        """Check whether the cart confirmation modal is visible.

        Returns:
            bool: True if the modal is visible, otherwise False.
        """
        is_open = self.is_root_visible()

        if is_open:
            logger.info("Cart confirmation modal is visible.")
        else:
            logger.info("Cart confirmation modal is not visible.")

        return is_open

    def get_title(self) -> str:
        """Get the title displayed in the cart confirmation modal."""
        return self.text_of(CartModalLocator.TITLE)

    def get_message(self) -> str:
        """Get the confirmation message displayed in the modal."""
        return self.text_of(CartModalLocator.MESSAGE)

    def click_view_cart(self) -> None:
        """Navigate to the shopping cart from the confirmation modal."""
        self.click(CartModalLocator.VIEW_CART)
        self._waits.page.wait_for_url_contains("/view_cart")

        logger.info("Navigated to the cart from the confirmation modal.")

    def continue_shopping(self) -> None:
        """Close the modal and continue shopping."""
        self.click(CartModalLocator.CONTINUE_SHOPPING)
        self._waits.element.wait_for_invisibility(CartModalLocator.MODAL)

        logger.info("Closed the cart confirmation modal.")
