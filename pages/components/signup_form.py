import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from core.waits import Waits
from pages.base.base_component import BaseComponent

logger = logging.getLogger(__name__)


class SignupLocators:
    """Locators for the initial signup form. Children are relative to the root."""

    SIGNUP_FORM = (By.CLASS_NAME, "signup-form")  # component root
    NAME = (By.CSS_SELECTOR, "input[data-qa='signup-name']")
    EMAIL = (By.CSS_SELECTOR, "input[data-qa='signup-email']")
    SIGNUP_BUTTON = (By.CSS_SELECTOR, "button[data-qa='signup-button']")


class SignupForm(BaseComponent):
    """The initial (name + email) signup form on the login/signup page."""

    def __init__(self, driver: WebDriver, waits: Waits | None = None) -> None:
        super().__init__(driver, root=SignupLocators.SIGNUP_FORM, waits=waits)

    def submit(self, name: str, email_address: str) -> None:
        """Fill and submit the initial signup form."""
        logger.info("Submitting initial signup form")
        self.type_text(SignupLocators.NAME, name)
        self.type_text(SignupLocators.EMAIL, email_address)
        self.click(SignupLocators.SIGNUP_BUTTON)
