"""Explicit waits for elements located directly on the page."""
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC

from core.alias import Locator
from core.waits.base_wait import BaseWait


class ElementWaits(BaseWait):
    """Waits for single and multiple page-level elements, text and attributes.

    Every method takes an optional ``timeout`` (seconds). All raise
    ``TimeoutException`` with a descriptive message when the condition is
    not met.
    """

    # ---------- Single element ----------

    def wait_for_presence(self, locator: Locator, timeout: float | None = None) -> WebElement:
        """Waits for an element to be present in the DOM (visibility not required)."""
        return self._until(
            EC.presence_of_element_located(locator), timeout, f"Presence of {locator}"
        )

    def wait_for_visibility(self, locator: Locator, timeout: float | None = None) -> WebElement:
        """Waits for an element to be present and visible."""
        return self._until(
            EC.visibility_of_element_located(locator), timeout, f"Visibility of {locator}"
        )

    def wait_for_clickable(
        self, locator: Locator | WebElement, timeout: float | None = None
    ) -> WebElement:
        """Waits for an element (locator or WebElement) to be visible and enabled."""
        return self._until(
            EC.element_to_be_clickable(locator), timeout, f"Clickability of {locator}"
        )

    def wait_for_invisibility(
        self, locator: Locator, timeout: float | None = None
    ) -> WebElement | bool:
        """Waits for an element to become invisible or be removed from the DOM."""
        return self._until(
            EC.invisibility_of_element_located(locator), timeout, f"Invisibility of {locator}"
        )

    def wait_for_selected(self, locator: Locator, timeout: float | None = None) -> bool:
        """Waits for a checkbox, radio button or option to be selected."""
        return self._until(
            EC.element_located_to_be_selected(locator), timeout, f"Selected state of {locator}"
        )

    # ---------- Multiple elements ----------

    def wait_for_presence_of_all(
        self, locator: Locator, timeout: float | None = None
    ) -> list[WebElement]:
        """Waits for at least one matching element to be present in the DOM."""
        return self._until(
            EC.presence_of_all_elements_located(locator), timeout, f"Presence of all {locator}"
        )

    def wait_for_visibility_of_all(
        self, locator: Locator, timeout: float | None = None
    ) -> list[WebElement]:
        """Waits for all matching elements to be visible."""
        return self._until(
            EC.visibility_of_all_elements_located(locator), timeout, f"Visibility of all {locator}"
        )

    def wait_for_visibility_of_any(
        self, locator: Locator, timeout: float | None = None
    ) -> list[WebElement]:
        """Waits for at least one matching element to be visible."""
        return self._until(
            EC.visibility_of_any_elements_located(locator), timeout, f"Visibility of any {locator}"
        )

    # ---------- Text and attributes ----------

    def wait_for_text_present(
        self, locator: Locator, text: str, timeout: float | None = None
    ) -> bool:
        """Waits for ``text`` to appear inside the element."""
        return self._until(
            EC.text_to_be_present_in_element(locator, text), timeout,
            f"Text {text!r} in {locator}",
        )

    def wait_for_value_present(
        self, locator: Locator, value: str, timeout: float | None = None
    ) -> bool:
        """Waits for ``value`` to appear in the element's value attribute."""
        return self._until(
            EC.text_to_be_present_in_element_value(locator, value), timeout,
            f"Value {value!r} in {locator}",
        )

    def wait_for_attribute_contains(
        self, locator: Locator, attribute: str, value: str, timeout: float | None = None
    ) -> bool:
        """Waits for the element's ``attribute`` to contain ``value``."""
        return self._until(
            EC.text_to_be_present_in_element_attribute(locator, attribute, value), timeout,
            f"Attribute {attribute!r} containing {value!r} on {locator}",
        )
