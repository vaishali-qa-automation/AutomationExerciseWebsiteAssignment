"""Explicit waits for elements inside an already-located parent element."""
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement

from core.alias import Locator
from core.waits.base_wait import BaseWait


class ChildWaits(BaseWait):
    """Waits scoped to a parent WebElement.

    XPath child locators must be relative, e.g. ``".//p"``.
    Visibility waits already tolerate a missing child while polling, so no
    separate presence wait is needed before them (that would double the timeout).
    A stale parent raises ``StaleElementReferenceException`` immediately so the
    caller's retry can re-resolve it.
    """

    def wait_for_child_presence(
        self, parent: WebElement, child_locator: Locator, timeout: float | None = None
    ) -> WebElement:
        """Waits for a child to be present inside ``parent`` (visibility not required)."""
        return self._until(
            lambda _: parent.find_element(*child_locator), timeout,
            f"Presence of child {child_locator}",
        )

    def wait_for_child_visibility(
        self, parent: WebElement, child_locator: Locator, timeout: float | None = None
    ) -> WebElement:
        """Waits for a child inside ``parent`` to be visible."""

        def _child_is_visible(_: WebDriver) -> WebElement | bool:
            child = parent.find_element(*child_locator)
            return child if child.is_displayed() else False

        return self._until(_child_is_visible, timeout, f"Visibility of child {child_locator}")

    def wait_for_presence_of_all_children(
        self, parent: WebElement, child_locator: Locator, timeout: float | None = None
    ) -> list[WebElement]:
        """Waits for at least one matching child to be present inside ``parent``."""
        return self._until(
            lambda _: parent.find_elements(*child_locator) or False, timeout,
            f"Presence of children {child_locator}",
        )

    def wait_for_visibility_of_all_children(
        self, parent: WebElement, child_locator: Locator, timeout: float | None = None
    ) -> list[WebElement]:
        """Waits for all matching children inside ``parent`` to be visible."""

        def _all_children_visible(_: WebDriver) -> list[WebElement] | bool:
            children = parent.find_elements(*child_locator)
            if children and all(child.is_displayed() for child in children):
                return children
            return False

        return self._until(
            _all_children_visible, timeout, f"Visibility of all children {child_locator}"
        )
