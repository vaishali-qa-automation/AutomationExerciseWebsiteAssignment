import logging

from selenium.webdriver.common.by import By

from core.alias import Locator
from pages.base.base_component import BaseComponent

logger = logging.getLogger(__name__)


class HeaderComponentLocator:
    """Locators for navigation elements in the application header."""

    SIGNUP_AND_LOGIN_PAGE_NAV = (By.CSS_SELECTOR, "a[href='/login']")
    PRODUCTS_VIEW_NAV = (By.CSS_SELECTOR, "a[href='/products']")
    CART_VIEW_NAV = (By.CSS_SELECTOR, "a[href='/view_cart']")
    LOGOUT_NAV = (By.CSS_SELECTOR, "a[href='/logout']")
    DELETE_ACCOUNT_NAV = (By.CSS_SELECTOR, "a[href='/delete_account']")
    LOGGED_IN_USER = (By.CSS_SELECTOR, "li > a > b")


class HeaderComponentClass(BaseComponent):
    """Header navigation, present on every page. Page-wide (no root)."""

    def _go(self, nav: Locator, expected_url_part: str, description: str) -> None:
        """Click a header link and wait for the URL.

        Raises:
            TimeoutException: If the link is not clickable or the URL is not reached.
        """
        logger.info("Navigating: %s.", description)
        self.click(nav)
        self._waits.page.wait_for_url_contains(expected_url_part)
        logger.info("Reached: %s.", description)

    def navigate_to_login_page(self) -> None:
        """Navigate to the login and signup page (URL contains ``/login``)."""
        self._go(HeaderComponentLocator.SIGNUP_AND_LOGIN_PAGE_NAV, "/login", "Login/Signup page")

    def navigate_to_products_page(self) -> None:
        """Navigate to the products page (URL contains ``/products``)."""
        self._go(HeaderComponentLocator.PRODUCTS_VIEW_NAV, "/products", "Products page")

    def navigate_to_cart_page(self) -> None:
        """Navigate to the shopping cart page (URL contains ``/view_cart``)."""
        self._go(HeaderComponentLocator.CART_VIEW_NAV, "/view_cart", "Cart page")

    def logout(self) -> None:
        """Log out the current user and wait for the login page."""
        self._go(HeaderComponentLocator.LOGOUT_NAV, "/login", "Logout")

    def delete_account(self) -> None:
        """Click Delete Account and wait for ``/delete_account``."""
        self._go(HeaderComponentLocator.DELETE_ACCOUNT_NAV, "/delete_account", "Delete Account")

    def get_logged_in_user_name(self) -> str:
        """Name of the logged-in user shown in the header."""
        return self.text_of(HeaderComponentLocator.LOGGED_IN_USER)
