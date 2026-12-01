import logging

from selenium.common import StaleElementReferenceException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement

from utilities.alias import Locator
from utilities.decorators import (
    logging_decorator,
    retry_on_exception,
)
from utilities.wait_utility import WaitUtility

logger = logging.getLogger(__name__)

Parent = Locator | WebElement

class BasePage:
    """Base framework class providing automated browser interaction helpers."""

    def __init__(self, driver: WebDriver) -> None:
        """Initializes BaseClass with a Selenium WebDriver instance.

        Args:
            driver: The Selenium WebDriver instance.
        """
        self.driver = driver
        self.wait = WaitUtility(self.driver)

    def navigate(self, url: str) -> None:
        """Navigates to a URL.
        Args:
            url: The URL to navigate.
        """
        self.driver.get(url)

    @logging_decorator
    def locate_element(
            self, locator: Locator, timeout: float | None = None
    ) -> WebElement:
        """Waits for an element to be present and visible in the DOM.

        Args:
            locator: A tuple containing the locator strategy and target value.
            timeout: Custom wait time in seconds. Defaults to the default timeout.

        Returns:
            The visible WebElement.

        Raises:
            TimeoutException: If the element is not present and visible within
                the timeout.
        """
        return self.wait.wait_for_visibility(locator, timeout)

    @logging_decorator
    def locate_elements(
            self, locator: Locator, timeout: float | None = None
    ) -> list[WebElement]:
        """Waits for all matching elements to be visible and returns them.

        Args:
            locator: A tuple containing the locator strategy and target value,
                e.g. ``(By.CSS_SELECTOR, ".row")``.
            timeout: Custom wait time in seconds. Defaults to the default timeout.

        Returns:
            A list of visible WebElements matching the locator.

        Raises:
            TimeoutException: If no matching elements are found, or not all of
                them are visible, within the timeout.
        """
        return self.wait.wait_for_visibility_of_all(locator, timeout)

    def locate_present_elements(
            self, locator: Locator, timeout: float | None = None
    ) -> list[WebElement]:
        """Waits for all matching elements to be present and returns them.

        Args:
            locator: A tuple containing the locator strategy and target value,
                e.g. ``(By.CSS_SELECTOR, ".row")``.
            timeout: Custom wait time in seconds. Defaults to the default timeout.

        Returns:
            A list of present WebElements matching the locator.

        Raises:
            TimeoutException: If no matching elements are found, or not all of
                them are present, within the timeout.
        """
        return self.wait.wait_for_presence_of_all(locator, timeout)

    def _resolve_parent(
            self, parent: Parent, timeout: float | None = None
    ) -> WebElement:
        """Resolves a parent locator or element into a WebElement.

        Args:
            parent: Either a locator tuple or an already located WebElement.
            timeout: Custom wait time in seconds used when ``parent`` is a locator.

        Returns:
            The parent WebElement.

        Raises:
            TimeoutException: If a parent locator is not present within the timeout.
        """
        if isinstance(parent, WebElement):
            return parent
        return self.locate_element(parent, timeout)

    @logging_decorator
    @retry_on_exception(
        times=2, delay=0.2, exceptions=(StaleElementReferenceException,)
    )
    def locate_child_element(
            self,
            parent: Parent,
            child_locator: Locator,
            timeout: float | None = None,
    ) -> WebElement | bool:
        """Waits for a child element inside a parent to be present and visible.

        Args:
            parent: Parent locator tuple or an already located WebElement.
            child_locator: Locator tuple of the child. XPath locators must be
                relative, e.g. ``".//p"``.
            timeout: Custom wait time in seconds. Defaults to the default timeout.

        Returns:
            The visible child WebElement.

        Raises:
            TimeoutException: If the parent or child is not found, or the child
                is not visible, within the timeout.
        """
        parent_element = self._resolve_parent(parent, timeout)
        self.wait.wait_for_child_presence(parent_element, child_locator, timeout)
        return self.wait.wait_for_child_visibility(
            parent_element, child_locator, timeout
        )

    @logging_decorator
    @retry_on_exception(
        times=2, delay=0.2, exceptions=(StaleElementReferenceException,)
    )
    def locate_child_elements(
            self,
            parent: Parent,
            child_locator: Locator,
            timeout: float | None = None,
    ) -> list[WebElement] | bool:
        """Waits for all matching children inside a parent to be visible.

        Args:
            parent: Parent locator tuple or an already located WebElement.
            child_locator: Locator tuple matching one or more children.
            timeout: Custom wait time in seconds. Defaults to the default timeout.

        Returns:
            A list of the visible child WebElements.

        Raises:
            TimeoutException: If the parent is not found, or the children are
                not all visible, within the timeout.
        """
        parent_element = self._resolve_parent(parent, timeout)
        self.wait.wait_for_presence_of_all_children(
            parent_element, child_locator, timeout
        )
        return self.wait.wait_for_visibility_of_all_children(
            parent_element, child_locator, timeout
        )

    @logging_decorator
    @retry_on_exception(
        times=2, delay=0.2, exceptions=(StaleElementReferenceException,)
    )
    def click_element(self, locator: Locator | WebElement) -> None:
        """
        Waits for an element to be clickable by its locator and clicks it.
        Args:
            locator: locator to locate element and click it

        Returns: None

        """
        element = self.wait.wait_for_clickable(locator, timeout=20)
        element.click()

    @logging_decorator
    @retry_on_exception(
        times=2, delay=0.2, exceptions=(StaleElementReferenceException,)
    )
    def enter_text(self, locator: tuple[str, str], text: str) -> None:
        """
        Wait for an input element, clear it, and enter text using its locator.
        Args:
            locator: locator to locate element and enter text.
            text: text to enter

        Returns: None

        """
        # Click using the locator to prevent stale element issues
        self.click_element(locator)

        # Grab the fresh element reference to interact with it directly
        element = self.locate_element(locator)
        element.clear()
        element.send_keys(text)

    @logging_decorator
    def count_elements(self, locator: Locator) -> int:
        """Returns how many elements currently match, without waiting.

        Args:
            locator: A tuple containing the locator strategy and target value.

        Returns:
            Number of matching elements, which may be zero.
        """
        return len(self.driver.find_elements(*locator))
