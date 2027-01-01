"""Base for any UI region (header, table, modal, form) AND for pages.

Composes finder/actions/state instead of inheriting a god class, and
scopes every lookup to an optional root locator.
"""
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement

from core.alias import Locator, Scope
from core.dropdown_actions import DropdownActions
from core.element_actions import ElementActions
from core.element_finder import ElementFinder
from core.element_state import ElementState
from core.waits import Waits


class BaseComponent:
    def __init__(
        self,
        driver: WebDriver,
        root: Scope | None = None,
        waits: Waits | None = None,
    ) -> None:
        self._driver = driver
        # Prefer a locator: it is re-resolved on every call and never goes stale.
        # A WebElement is accepted only for items identified by position (e.g. a product tile).
        self._root = root
        self._waits = waits or Waits.create(driver)
        self._finder = ElementFinder(self._waits.element, self._waits.child)
        self._actions = ElementActions(self._finder, self._waits.element)
        self._state = ElementState(driver, self._finder, self._waits.element)
        self._dropdowns = DropdownActions(self._finder)

    # ---- scoped to root (or whole page when root is None) ----
    def find(self, locator: Locator, timeout: float | None = None) -> WebElement:
        return self._finder.find(locator, timeout, scope=self._root)

    def find_all(self, locator: Locator, timeout: float | None = None) -> list[WebElement]:
        """All matches, waiting until every one is visible."""
        return self._finder.find_all(locator, timeout, scope=self._root)

    def find_present(self, locator: Locator, timeout: float | None = None) -> list[WebElement]:
        """All matches present in the DOM, hidden ones included (e.g. carousel slides)."""
        return self._finder.find_present(locator, timeout, scope=self._root)

    def click(self, locator: Locator) -> None:
        self._actions.click(locator, scope=self._root)

    def type_text(self, locator: Locator, text: str) -> None:
        self._actions.type_text(locator, text, scope=self._root)

    def set_checked(self, locator: Locator, checked: bool) -> None:
        """Make a checkbox checked/unchecked, clicking only if needed."""
        self._actions.set_checked(locator, checked, scope=self._root)

    def select_option(self, locator: Locator, value: str | int, by: str = "text") -> None:
        """Select an option in a <select> inside the root. ``by``: text | value | index."""
        self._dropdowns.select_option(locator, value, by, scope=self._root)

    def text_of(self, locator: Locator) -> str:
        return self._state.text(locator, scope=self._root)

    def elements(self, locator: Locator) -> list[WebElement]:
        """Matches right now inside the root (whole page if no root); never waits, may be empty."""
        return self._state.elements(locator, scope=self._root)

    def count(self, locator: Locator) -> int:
        """Non-waiting count of matches inside the root; may be zero."""
        return self._state.count(locator, scope=self._root)

    # ---- page-level visibility check (not scoped) ----
    def is_visible(self, locator: Locator, timeout: float | None = None) -> bool:
        return self._state.is_visible(locator, timeout)

    # ---- the root itself ----
    def is_root_visible(self, timeout: float | None = None) -> bool:
        root = self._require_root()
        if isinstance(root, WebElement):
            return root.is_displayed()
        return self._state.is_visible(root, timeout)

    def root_element(self) -> WebElement:
        """The root WebElement, freshly resolved. Don't store it across page changes."""
        return self._finder.resolve_scope(self._require_root())

    def _require_root(self) -> Scope:
        if self._root is None:
            raise ValueError(f"{type(self).__name__} has no root locator.")
        return self._root
