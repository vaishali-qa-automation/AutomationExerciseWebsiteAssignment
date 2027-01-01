import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from core.alias import Locator
from core.waits import Waits
from pages.base.base_component import BaseComponent

logger = logging.getLogger(__name__)


class LoginLocators:
    """Locators for the login form. Children are relative to the form root."""

    LOGIN_FORM = (By.CLASS_NAME, "login-form")  # component root
    EMAIL_ADDRESS = (By.CSS_SELECTOR, "input[data-qa='login-email']")
    PASSWORD = (By.CSS_SELECTOR, "input[data-qa='login-password']")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[data-qa='login-button']")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "p")  # only exists after a failed login


class LoginForm(BaseComponent):
    """The login form on the login/signup page."""

    def __init__(self, driver: WebDriver, waits: Waits | None = None) -> None:
        super().__init__(driver, root=LoginLocators.LOGIN_FORM, waits=waits)

    def login(self, username: str, password: str) -> None:
        """Fill and submit the login form."""
        logger.info("Entering login credentials")
        self.type_text(LoginLocators.EMAIL_ADDRESS, username)
        self.type_text(LoginLocators.PASSWORD, password)
        self.click(LoginLocators.LOGIN_BUTTON)

    def get_error_message(self) -> str:
        """Error text shown after a failed login."""
        return self.text_of(LoginLocators.ERROR_MESSAGE)

    # ---- HTML5 validation state ----
    def get_username_validation_message(self) -> str:
        return self.find(LoginLocators.EMAIL_ADDRESS).get_attribute("validationMessage")

    def get_password_validation_message(self) -> str:
        return self.find(LoginLocators.PASSWORD).get_attribute("validationMessage")

    def is_username_missing(self) -> bool:
        return self._validity(LoginLocators.EMAIL_ADDRESS, "valueMissing")

    def is_username_format_invalid(self) -> bool:
        """True when the email format is rejected (``typeMismatch``)."""
        return self._validity(LoginLocators.EMAIL_ADDRESS, "typeMismatch")

    def is_password_missing(self) -> bool:
        return self._validity(LoginLocators.PASSWORD, "valueMissing")

    def _validity(self, locator: Locator, flag: str) -> bool:
        return self._driver.execute_script(
            f"return arguments[0].validity.{flag};", self.find(locator)
        )
