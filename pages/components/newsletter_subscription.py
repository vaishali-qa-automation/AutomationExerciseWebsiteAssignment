import logging

from selenium.webdriver.common.by import By

from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class NewsletterLocators:
    # The site's real ID is misspelled ("susbscribe"). Do not "fix" it.
    EMAIL = (By.ID, "susbscribe_email")
    SUBMIT = (By.ID, "subscribe")
    SUCCESS = (By.ID, "success-subscribe")  # verify against your DOM


class NewsletterSubscription(BasePage):
    """Footer newsletter form, present on every page."""

    def subscribe(self, email_address: str) -> None:
        email = (email_address or "").strip()
        if not email:
            raise ValueError("Email address cannot be empty.")

        logger.info("Submitting newsletter subscription.")  # no PII in logs
        self.enter_text(NewsletterLocators.EMAIL, email)
        self.click_element(NewsletterLocators.SUBMIT)

    def is_success_message_visible(self) -> bool:
        return self.wait.is_element_visible(NewsletterLocators.SUCCESS)