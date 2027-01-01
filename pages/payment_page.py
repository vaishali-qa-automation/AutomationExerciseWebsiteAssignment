import logging

from selenium.webdriver.common.by import By

from pages.base.base_page import BasePage

logger = logging.getLogger(__name__)


class PaymentPageLocator:
    """Locators for elements on the payment page."""

    PAYMENT_FORM = (By.ID, "payment-form")

    NAME_ON_CARD = (By.CSS_SELECTOR, "input[data-qa='name-on-card']")
    CARD_NUMBER = (By.CSS_SELECTOR, "input[data-qa='card-number']")
    CVC = (By.CSS_SELECTOR, "input[data-qa='cvc']")
    EXPIRY_MONTH = (By.CSS_SELECTOR, "input[data-qa='expiry-month']")
    EXPIRY_YEAR = (By.CSS_SELECTOR, "input[data-qa='expiry-year']")
    PAY_BUTTON = (By.CSS_SELECTOR, "button[data-qa='pay-button']")

    SUCCESS_MESSAGE = (By.CSS_SELECTOR, "#success_message .alert-success")
    ORDER_PLACED = (By.CSS_SELECTOR, "[data-qa='order-placed']")


class PaymentPageClass(BasePage):
    """Page object for the payment page.

    Uses BasePage's constructor ``(driver, waits=None)`` unchanged.
    """

    PAYMENT_URL = "https://www.automationexercise.com/payment"

    def enter_name_on_card(self, name: str) -> None:
        """Enter the name printed on the payment card."""
        logger.info("Entering name on card: '%s'", name)
        self.type_text(PaymentPageLocator.NAME_ON_CARD, name)

    def enter_card_number(self, card_number: str) -> None:
        """Enter the payment card number."""
        logger.info("Entering card number.")  # never log the number
        self.type_text(PaymentPageLocator.CARD_NUMBER, card_number)

    def enter_cvc(self, cvc: str) -> None:
        """Enter the card verification code."""
        logger.info("Entering CVC.")
        self.type_text(PaymentPageLocator.CVC, cvc)

    def enter_expiry_month(self, expiry_month: str) -> None:
        """Enter the two-digit card expiry month."""
        logger.info("Entering card expiry month: '%s'.", expiry_month)
        self.type_text(PaymentPageLocator.EXPIRY_MONTH, expiry_month)

    def enter_expiry_year(self, expiry_year: str) -> None:
        """Enter the four-digit card expiry year."""
        logger.info("Entering card expiry year: '%s'.", expiry_year)
        self.type_text(PaymentPageLocator.EXPIRY_YEAR, expiry_year)

    def enter_card_details(
        self,
        name: str,
        card_number: str,
        cvc: str,
        expiry_month: str,
        expiry_year: str,
    ) -> None:
        """Enter all required payment card details."""
        logger.info("Entering payment card details.")

        self.enter_name_on_card(name)
        self.enter_card_number(card_number)
        self.enter_cvc(cvc)
        self.enter_expiry_month(expiry_month)
        self.enter_expiry_year(expiry_year)

    def pay_and_confirm_order(self) -> None:
        """Submit the payment and confirm the order.

        Raises:
            TimeoutException: If the payment button cannot be clicked.
        """
        logger.info("Clicking Pay and Confirm Order.")
        self.click(PaymentPageLocator.PAY_BUTTON)
        logger.info("Payment form submitted.")

    def is_order_placed_successfully(self) -> bool:
        """True if the order-placed confirmation is visible."""
        is_successful = self.is_visible(PaymentPageLocator.ORDER_PLACED, timeout=10)

        if is_successful:
            logger.info("Order placed successfully.")
        else:
            logger.warning("Order success message was not displayed.")

        return is_successful
