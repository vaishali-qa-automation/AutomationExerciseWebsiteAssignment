from selenium.webdriver.support.select import Select

from pages.base_page import BasePage
from utilities.decorators import logging_decorator


class DropdownComponent(BasePage):


    @logging_decorator
    def select_option(
            self, locator: tuple[str, str], value: str | int, by: str = "text"
    ) -> None:
        """Selects an option from a standard HTML <select> dropdown element.

        Args:
            locator: A tuple containing the locator strategy and target value
                (e.g., `(By.ID, "country-dropdown")`).
            value: The target string (for 'text' or 'value') or integer (for 'index')
                to select.
            by: Selection strategy to use. Options are:
                - `"text"` (default): Matches visible text of the option.
                - `"value"`: Matches the HTML 'value' attribute of the option.
                - `"index"`: Matches zero-based index of the option.

        Raises:
            ValueError: If an invalid `by` strategy is provided or value type mismatches.
            NoSuchElementException: If the element or target option isn't found.
            UnexpectedTagNameException: If target element isn't an HTML `<select>`.
        """
        # 1. Wait until dropdown element is present and visible
        dropdown_element = self.locate_element(locator)

        # 2. Wrap element in Selenium's Select wrapper class
        select = Select(dropdown_element)

        # 3. Perform selection based on passed strategy
        strategy = by.lower()
        if strategy == "text":
            select.select_by_visible_text(str(value))
        elif strategy == "value":
            select.select_by_value(str(value))
        elif strategy == "index":
            if not isinstance(value, int):
                raise ValueError(
                    f"Selection strategy 'index' requires an integer value, got {type(value)}"
                )
            select.select_by_index(value)
        else:
            raise ValueError(
                f"Invalid selection strategy '{by}'. Use 'text', 'value', or 'index'."
            )