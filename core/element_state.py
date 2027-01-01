"""Read-only questions about the page: visibility, counts, text."""
from selenium.common import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement

from core.element_finder import ElementFinder
from core.alias import Locator, Scope
from core.waits import ElementWaits


class ElementState:
    def __init__(
        self, driver: WebDriver, finder: ElementFinder, element_waits: ElementWaits
    ) -> None:
        self._driver = driver
        self._finder = finder
        self._waits = element_waits

    def elements(self, locator: Locator, scope: Scope | None = None) -> list[WebElement]:
        """Non-waiting lookup: whatever matches right now, possibly an empty list."""
        if scope is None:
            return self._driver.find_elements(*locator)
        return self._finder.resolve_scope(scope).find_elements(*locator)

    def count(self, locator: Locator, scope: Scope | None = None) -> int:
        """Non-waiting count (may be zero). Scoped to ``scope`` when given."""
        return len(self.elements(locator, scope))

    def is_visible(self, locator: Locator, timeout: float | None = None) -> bool:
        try:
            self._waits.wait_for_visibility(locator, timeout)
            return True
        except TimeoutException:
            return False

    def is_not_visible(self, locator: Locator, timeout: float | None = None) -> bool:
        try:
            self._waits.wait_for_invisibility(locator, timeout)
            return True
        except TimeoutException:
            return False

    def text(self, locator: Locator, scope: Scope | None = None) -> str:
        return self._finder.find(locator, scope=scope).text
