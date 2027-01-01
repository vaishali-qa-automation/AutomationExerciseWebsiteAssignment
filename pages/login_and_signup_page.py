import logging

from selenium.webdriver.remote.webdriver import WebDriver

from core.waits import Waits
from pages.base.base_page import BasePage
from pages.components.headers_components import HeaderComponentClass
from pages.components.login_form import LoginForm
from pages.components.signup_form import SignupForm

logger = logging.getLogger(__name__)


class LoginAndSignUpPageClass(BasePage):
    """The /login page: a login form and a signup form side by side."""

    def __init__(self, driver: WebDriver, waits: Waits | None = None) -> None:
        super().__init__(driver, waits=waits)
        shared = self._waits

        self.header_component = HeaderComponentClass(driver, waits=shared)
        self.login_form = LoginForm(driver, waits=shared)
        self.signup_form = SignupForm(driver, waits=shared)

    def login(self, username: str, password: str) -> None:
        """Open the login page and log in."""
        self.header_component.navigate_to_login_page()
        self.login_form.login(username, password)

    def enter_signup_details(self, name: str, email_address: str) -> None:
        """Open the login page and submit the initial signup form."""
        self.header_component.navigate_to_login_page()
        self.signup_form.submit(name, email_address)
