"""Selecting options in standard HTML <select> elements."""
from selenium.common import StaleElementReferenceException
from selenium.webdriver.support.select import Select

from core.alias import Locator, Scope
from core.element_finder import ElementFinder
from utilities.decorators import logging_decorator, retry_on_exception

_STRATEGIES = ("text", "value", "index")


class DropdownActions:
    """Wraps Selenium's Select. Works on any <select>, on any page or component."""

    def __init__(self, finder: ElementFinder) -> None:
        self._finder = finder

    @logging_decorator
    @retry_on_exception(times=2, delay=0.2, exceptions=(StaleElementReferenceException,))
    def select_option(
        self,
        locator: Locator,
        value: str | int,
        by: str = "text",
        scope: Scope | None = None,
    ) -> None:
        """Selects an option from a standard HTML <select> dropdown.

        Args:
            locator: Locator of the <select>, e.g. ``(By.ID, "country")``.
            value: Text or value (str), or zero-based index (int).
            by: ``"text"`` (default), ``"value"`` or ``"index"``.
            scope: Optional parent to search inside.

        Raises:
            ValueError: Invalid ``by``, or ``by="index"`` with a non-int value.
            NoSuchElementException: The target option does not exist.
            UnexpectedTagNameException: The element is not a <select>.
        """
        strategy = by.lower()
        # Validate first, so bad input fails before touching the browser.
        if strategy not in _STRATEGIES:
            raise ValueError(f"Invalid selection strategy '{by}'. Use 'text', 'value', or 'index'.")
        if strategy == "index" and not isinstance(value, int):
            raise ValueError(
                f"Selection strategy 'index' requires an integer value, got {type(value)}"
            )

        select = Select(self._finder.find(locator, scope=scope))  # fresh element each attempt
        if strategy == "text":
            select.select_by_visible_text(str(value))
        elif strategy == "value":
            select.select_by_value(str(value))
        else:
            select.select_by_index(value)
