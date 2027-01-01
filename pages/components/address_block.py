from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from core.alias import Locator
from core.waits import Waits
from pages.base.base_component import BaseComponent


class AddressLocators:
    """Locators relative to one address block."""

    NAME = (By.CSS_SELECTOR, ".address_firstname.address_lastname")
    LINE = (By.CSS_SELECTOR, ".address_address1.address_address2")
    CITY_STATE_POSTCODE = (
        By.CSS_SELECTOR,
        ".address_city.address_state_name.address_postcode",
    )
    COUNTRY = (By.CSS_SELECTOR, ".address_country_name")
    PHONE = (By.CSS_SELECTOR, ".address_phone")


class AddressBlock(BaseComponent):
    """An address panel. The root decides which one (delivery or billing)."""

    def __init__(self, driver: WebDriver, root: Locator, waits: Waits | None = None) -> None:
        super().__init__(driver, root=root, waits=waits)

    def details(self) -> dict:
        """Name, address lines, city/state/postcode, country and phone."""
        # Presence (not visibility): an empty address line has no size, so Selenium
        # would treat it as not displayed. Empty lines are filtered out below.
        lines = [el.text for el in self.find_present(AddressLocators.LINE) if el.text.strip()]
        return {
            "name": self.text_of(AddressLocators.NAME),
            "address_lines": lines,
            "city_state_postcode": self.text_of(AddressLocators.CITY_STATE_POSTCODE),
            "country": self.text_of(AddressLocators.COUNTRY),
            "phone": self.text_of(AddressLocators.PHONE),
        }
