import logging

from selenium.webdriver.common.by import By

from models.user import User
from pages.base.base_page import BasePage

logger = logging.getLogger(__name__)


class AccountInformationLocators:
    """Locators for the account-information and address form."""

    TITLE_MR = (By.ID, "id_gender1")
    TITLE_MRS = (By.ID, "id_gender2")
    PASSWORD = (By.ID, "password")

    DATE_OF_BIRTH_DAY = (By.ID, "days")
    DATE_OF_BIRTH_MONTH = (By.ID, "months")
    DATE_OF_BIRTH_YEAR = (By.ID, "years")

    NEWSLETTER_CHECKBOX = (By.ID, "newsletter")
    SPECIAL_OFFERS_CHECKBOX = (By.ID, "optin")

    FIRST_NAME = (By.ID, "first_name")
    LAST_NAME = (By.ID, "last_name")
    COMPANY = (By.ID, "company")
    ADDRESS_1 = (By.ID, "address1")
    ADDRESS_2 = (By.ID, "address2")
    COUNTRY = (By.ID, "country")
    STATE = (By.ID, "state")
    CITY = (By.ID, "city")
    ZIPCODE = (By.ID, "zipcode")
    MOBILE_NUMBER = (By.ID, "mobile_number")

    CREATE_ACCOUNT_BUTTON = (By.CSS_SELECTOR, "button[data-qa='create-account']")
    ACCOUNT_CREATED_INFO = (By.CSS_SELECTOR, "h2[data-qa='account-created']")


class AccountInformationPage(BasePage):
    """Account details and address form shown after the initial signup."""

    def enter_account_information(self, user: User) -> None:
        """Fill the account and address sections from a User model."""
        L = AccountInformationLocators
        address = user.address
        dob = user.date_of_birth

        self._select_title(user.title)
        self.type_text(L.PASSWORD, user.password)

        self.select_option(L.DATE_OF_BIRTH_DAY, dob.day)
        self.select_option(L.DATE_OF_BIRTH_MONTH, dob.month)
        self.select_option(L.DATE_OF_BIRTH_YEAR, dob.year)

        self.set_checked(L.NEWSLETTER_CHECKBOX, user.subscribe_newsletter)
        self.set_checked(L.SPECIAL_OFFERS_CHECKBOX, user.receive_special_offers)

        self.type_text(L.FIRST_NAME, address.first_name)
        self.type_text(L.LAST_NAME, address.last_name)
        self.type_text(L.COMPANY, address.company)
        self.type_text(L.ADDRESS_1, address.address)
        self.type_text(L.ADDRESS_2, address.address_2)

        self.select_option(L.COUNTRY, address.country)
        self.type_text(L.STATE, address.state)
        self.type_text(L.CITY, address.city)
        self.type_text(L.ZIPCODE, address.zipcode)
        self.type_text(L.MOBILE_NUMBER, address.mobile_number)

    def create_account(self) -> None:
        """Submit the completed account information form."""
        self.click(AccountInformationLocators.CREATE_ACCOUNT_BUTTON)

    def is_account_created(self) -> bool:
        """True if the 'Account Created' confirmation is visible."""
        return self.is_visible(AccountInformationLocators.ACCOUNT_CREATED_INFO)

    def _select_title(self, title: str) -> None:
        """Select ``Mr`` or ``Mrs``.

        Raises:
            ValueError: If the title is not supported.
        """
        title_locators = {
            "Mr": AccountInformationLocators.TITLE_MR,
            "Mrs": AccountInformationLocators.TITLE_MRS,
        }
        if title not in title_locators:
            raise ValueError("Title must be either 'Mr' or 'Mrs'.")
        self.click(title_locators[title])
