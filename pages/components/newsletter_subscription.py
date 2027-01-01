import logging

from selenium.webdriver.common.by import By

from pages.base.base_component import BaseComponent

logger = logging.getLogger(__name__)


class NewsletterLocators:
    # The site's real ID is misspelled ("susbscribe").
    EMAIL = (By.ID, "susbscribe_email")
    SUBMIT = (By.ID, "subscribe")
    SUCCESS = (By.ID, "success-subscribe")  # verify against your DOM


class NewsletterSubscription(BaseComponent):
    """Footer newsletter form, present on every page. Page-wide (no root)."""

    def subscribe(self, email_address: str) -> None:
        email = (email_address or "").strip()
        if not email:
            raise ValueError("Email address cannot be empty.")

        logger.info("Submitting newsletter subscription.")  # no PII in logs
        self.type_text(NewsletterLocators.EMAIL, email)
        self.click(NewsletterLocators.SUBMIT)

    def is_success_message_visible(self) -> bool:
        return self.is_visible(NewsletterLocators.SUCCESS)
