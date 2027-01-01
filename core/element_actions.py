"""Things you DO to elements. Owns retry-on-stale for interactions."""
from selenium.common import StaleElementReferenceException

from core.element_finder import ElementFinder
from core.alias import Locator, Scope
from utilities.decorators import logging_decorator, retry_on_exception
from core.waits import ElementWaits

CLICK_TIMEOUT = 20


class ElementActions:
    def __init__(
        self,
        finder: ElementFinder,
        element_waits: ElementWaits,
        click_timeout: float | None = CLICK_TIMEOUT,
    ) -> None:
        self._finder = finder
        self._waits = element_waits
        self._click_timeout = click_timeout  # None -> the wait's default timeout

    @logging_decorator
    @retry_on_exception(times=2, delay=0.2, exceptions=(StaleElementReferenceException,))
    def click(self, locator: Locator, scope: Scope | None = None) -> None:
        # Re-resolve on every attempt so a stale reference is never reused.
        element = self._finder.find(locator, scope=scope)
        self._waits.wait_for_clickable(element, self._click_timeout).click()

    @logging_decorator
    @retry_on_exception(times=2, delay=0.2, exceptions=(StaleElementReferenceException,))
    def type_text(
        self, locator: Locator, text: str, scope: Scope | None = None, clear: bool = True
    ) -> None:
        element = self._finder.find(locator, scope=scope)
        self._waits.wait_for_clickable(element, self._click_timeout)
        if clear:
            element.clear()
        element.send_keys(text)

    @logging_decorator
    @retry_on_exception(times=2, delay=0.2, exceptions=(StaleElementReferenceException,))
    def set_checked(self, locator: Locator, checked: bool, scope: Scope | None = None) -> None:
        """Ensure a checkbox is checked/unchecked; clicks only when its state differs."""
        element = self._finder.find(locator, scope=scope)
        self._waits.wait_for_clickable(element, self._click_timeout)
        if element.is_selected() != checked:
            element.click()
