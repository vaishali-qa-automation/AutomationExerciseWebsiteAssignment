"""Locating elements. Answers one question: 'give me the element(s)'."""
from selenium.common import StaleElementReferenceException
from selenium.webdriver.remote.webelement import WebElement

from core.alias import Locator, Scope
from core.waits import ChildWaits, ElementWaits
from utilities.decorators import logging_decorator, retry_on_exception

_stale_retry = retry_on_exception(
    times=2, delay=0.2, exceptions=(StaleElementReferenceException,)
)


class ElementFinder:
    def __init__(self, element_waits: ElementWaits, child_waits: ChildWaits) -> None:
        self._element_waits = element_waits
        self._child_waits = child_waits

    def resolve_scope(self, scope: Scope, timeout: float | None = None) -> WebElement:
        if isinstance(scope, WebElement):
            return scope
        return self._element_waits.wait_for_visibility(scope, timeout)

    @logging_decorator
    def find(
        self, locator: Locator, timeout: float | None = None, scope: Scope | None = None
    ) -> WebElement:
        if scope is None:
            return self._element_waits.wait_for_visibility(locator, timeout)
        return self._find_in_scope(scope, locator, timeout)

    @logging_decorator
    def find_all(
        self, locator: Locator, timeout: float | None = None, scope: Scope | None = None
    ) -> list[WebElement]:
        if scope is None:
            return self._element_waits.wait_for_visibility_of_all(locator, timeout)
        return self._find_all_in_scope(scope, locator, timeout)

    @logging_decorator
    def find_present(
        self, locator: Locator, timeout: float | None = None, scope: Scope | None = None
    ) -> list[WebElement]:
        """Elements present in the DOM (hidden ones included)."""
        if scope is None:
            return self._element_waits.wait_for_presence_of_all(locator, timeout)
        return self._find_present_in_scope(scope, locator, timeout)

    @_stale_retry
    def _find_in_scope(self, scope, locator, timeout) -> WebElement:
        parent = self.resolve_scope(scope, timeout)
        return self._child_waits.wait_for_child_visibility(parent, locator, timeout)

    @_stale_retry
    def _find_all_in_scope(self, scope, locator, timeout) -> list[WebElement]:
        parent = self.resolve_scope(scope, timeout)
        return self._child_waits.wait_for_visibility_of_all_children(parent, locator, timeout)

    @_stale_retry
    def _find_present_in_scope(self, scope, locator, timeout) -> list[WebElement]:
        parent = self.resolve_scope(scope, timeout)
        return self._child_waits.wait_for_presence_of_all_children(parent, locator, timeout)
