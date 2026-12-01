
"""Utility module providing explicit wait helpers for Selenium WebDriver."""
from selenium.common import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utilities.alias import Locator
from utilities.decorators import logging_decorator


class WaitUtility:
    """Provides explicit wait methods that accept only locators.

    Every wait method takes an optional ``timeout``. When it is not supplied,
    the ``default_timeout`` set during initialization is used.

    Attributes:
        driver: The Selenium WebDriver instance.
        default_timeout: Default wait time in seconds.
    """

    DEFAULT_TIMEOUT = 10
    POLL_FREQUENCY = 0.5

    def __init__(self, driver: WebDriver, default_timeout: int = DEFAULT_TIMEOUT):
        """Initializes WaitUtility.

        Args:
            driver: The Selenium WebDriver instance.
            default_timeout: Default wait time in seconds used when a method
                is called without a ``timeout`` value.
        """
        self.driver = driver
        self.default_timeout = default_timeout

    def _wait(self, timeout: float | None = None) -> WebDriverWait:
        """Creates a WebDriverWait with the given or default timeout.

        Args:
            timeout: Wait time in seconds. Falls back to ``default_timeout``
                if None.

        Returns:
            A configured WebDriverWait instance.
        """
        return WebDriverWait(
            self.driver,
            timeout if timeout is not None else self.default_timeout,
            poll_frequency=self.POLL_FREQUENCY,
        )

    # ---------- Single element waits ----------

    @logging_decorator
    def wait_for_presence(
        self, locator: Locator, timeout: float | None = None
    ) -> WebElement:
        """Waits for an element to be present in the DOM.

        The element does not need to be visible.

        Args:
            locator: Locator tuple, e.g. ``(By.ID, "login")``.
            timeout: Custom wait time in seconds. Defaults to ``default_timeout``.

        Returns:
            The located WebElement.

        Raises:
            TimeoutException: If the element is not present within the timeout.
        """
        return self._wait(timeout).until(EC.presence_of_element_located(locator))

    @logging_decorator
    def wait_for_visibility(
        self, locator: Locator, timeout: float | None = None
    ) -> WebElement:
        """Waits for an element to be present in the DOM and visible.

        Args:
            locator: Locator tuple, e.g. ``(By.ID, "login")``.
            timeout: Custom wait time in seconds. Defaults to ``default_timeout``.

        Returns:
            The visible WebElement.

        Raises:
            TimeoutException: If the element is not visible within the timeout.
        """
        return self._wait(timeout).until(EC.visibility_of_element_located(locator))

    @logging_decorator
    def wait_for_clickable(
        self, locator: Locator | WebElement, timeout: float | None = None
    ) -> WebElement:
        """Waits for an element to be visible and enabled.

        Args:
            locator: Locator tuple, e.g. ``(By.ID, "login")``.
            timeout: Custom wait time in seconds. Defaults to ``default_timeout``.

        Returns:
            The clickable WebElement.

        Raises:
            TimeoutException: If the element is not clickable within the timeout.
        """
        return self._wait(timeout).until(EC.element_to_be_clickable(locator))

    @logging_decorator
    def wait_for_invisibility(
        self, locator: Locator, timeout: float | None = None
    ) -> WebElement | bool:
        """Waits for an element to become invisible or be removed from the DOM.

        Args:
            locator: Locator tuple, e.g. ``(By.CSS_SELECTOR, ".spinner")``.
            timeout: Custom wait time in seconds. Defaults to ``default_timeout``.

        Returns:
            True (or the element, depending on the Selenium version) once the
            element is invisible.

        Raises:
            TimeoutException: If the element is still visible after the timeout.
        """
        return self._wait(timeout).until(EC.invisibility_of_element_located(locator))

    @logging_decorator
    def wait_for_selected(
        self, locator: Locator, timeout: float | None = None
    ) -> bool:
        """Waits for an element (checkbox, radio button, option) to be selected.

        Args:
            locator: Locator tuple of the selectable element.
            timeout: Custom wait time in seconds. Defaults to ``default_timeout``.

        Returns:
            True once the element is selected.

        Raises:
            TimeoutException: If the element is not selected within the timeout.
        """
        return self._wait(timeout).until(EC.element_located_to_be_selected(locator))

    # ---------- Multiple element waits ----------

    @logging_decorator
    def wait_for_presence_of_all(
        self, locator: Locator, timeout: float | None = None
    ) -> list[WebElement]:
        """Waits for at least one matching element to be present in the DOM.

        Args:
            locator: Locator tuple matching one or more elements.
            timeout: Custom wait time in seconds. Defaults to ``default_timeout``.

        Returns:
            A list of the located WebElements.

        Raises:
            TimeoutException: If no matching element is present within the timeout.
        """
        return self._wait(timeout).until(EC.presence_of_all_elements_located(locator))

    @logging_decorator
    def wait_for_visibility_of_all(
        self, locator: Locator, timeout: float | None = None
    ) -> list[WebElement]:
        """Waits for all matching elements to be visible.

        Args:
            locator: Locator tuple matching one or more elements.
            timeout: Custom wait time in seconds. Defaults to ``default_timeout``.

        Returns:
            A list of the visible WebElements.

        Raises:
            TimeoutException: If not all elements are visible within the timeout.
        """
        return self._wait(timeout).until(
            EC.visibility_of_all_elements_located(locator)
        )

    @logging_decorator
    def wait_for_visibility_of_any(
        self, locator: Locator, timeout: float | None = None
    ) -> list[WebElement]:
        """Waits for at least one matching element to be visible.

        Args:
            locator: Locator tuple matching one or more elements.
            timeout: Custom wait time in seconds. Defaults to ``default_timeout``.

        Returns:
            A list of the visible WebElements.

        Raises:
            TimeoutException: If no matching element is visible within the timeout.
        """
        return self._wait(timeout).until(
            EC.visibility_of_any_elements_located(locator)
        )

    # ---------- Text and attribute waits ----------

    @logging_decorator
    def wait_for_text_present(
        self, locator: Locator, text: str, timeout: float | None = None
    ) -> bool:
        """Waits for the given text to appear inside an element.

        Args:
            locator: Locator tuple of the element.
            text: Text expected to be present in the element.
            timeout: Custom wait time in seconds. Defaults to ``default_timeout``.

        Returns:
            True once the text is present.

        Raises:
            TimeoutException: If the text does not appear within the timeout.
        """
        return self._wait(timeout).until(
            EC.text_to_be_present_in_element(locator, text)
        )

    @logging_decorator
    def wait_for_value_present(
        self, locator: Locator, value: str, timeout: float | None = None
    ) -> bool:
        """Waits for the given text to appear in an element's value attribute.

        Args:
            locator: Locator tuple of the element (e.g. an input field).
            value: Text expected in the element's ``value`` attribute.
            timeout: Custom wait time in seconds. Defaults to ``default_timeout``.

        Returns:
            True once the value is present.

        Raises:
            TimeoutException: If the value does not appear within the timeout.
        """
        return self._wait(timeout).until(
            EC.text_to_be_present_in_element_value(locator, value)
        )

    @logging_decorator
    def wait_for_attribute_contains(
        self,
        locator: Locator,
        attribute: str,
        value: str,
        timeout: float | None = None,
    ) -> bool:
        """Waits for an element's attribute to contain the given value.

        Args:
            locator: Locator tuple of the element.
            attribute: Name of the attribute to check, e.g. ``"class"``.
            value: Text expected inside the attribute value.
            timeout: Custom wait time in seconds. Defaults to ``default_timeout``.

        Returns:
            True once the attribute contains the value.

        Raises:
            TimeoutException: If the attribute does not contain the value
                within the timeout.
        """
        return self._wait(timeout).until(
            EC.text_to_be_present_in_element_attribute(locator, attribute, value)
        )

    # ---------- Frame wait ----------

    @logging_decorator
    def wait_for_frame_and_switch(
        self, locator: Locator, timeout: float | None = None
    ) -> bool:
        """Waits for a frame to be available and switches to it.

        Args:
            locator: Locator tuple of the frame or iframe.
            timeout: Custom wait time in seconds. Defaults to ``default_timeout``.

        Returns:
            True once the driver has switched to the frame.

        Raises:
            TimeoutException: If the frame is not available within the timeout.
        """
        return self._wait(timeout).until(
            EC.frame_to_be_available_and_switch_to_it(locator)
        )

    @logging_decorator
    def wait_for_url_to_be(self, url: str, timeout: float | None = None) -> bool:
        """Waits for the current URL to exactly match the given URL.

        Args:
            url: The full URL expected, e.g. ``"https://example.com/dashboard"``.
            timeout: Custom wait time in seconds. Defaults to ``default_timeout``.

        Returns:
            True once the current URL exactly matches the given URL.

        Raises:
            TimeoutException: If the URL does not match within the timeout.
        """
        return self._wait(timeout).until(EC.url_to_be(url))

    @logging_decorator
    def wait_for_url_contains(
            self, partial_url: str, timeout: float | None = None
    ) -> bool:
        """Waits for the current URL to contain the given text.

        Args:
            partial_url: Text expected somewhere in the URL, e.g. ``"/dashboard"``.
            timeout: Custom wait time in seconds. Defaults to ``default_timeout``.

        Returns:
            True once the current URL contains the given text.

        Raises:
            TimeoutException: If the URL does not contain the text within the timeout.
        """
        return self._wait(timeout).until(EC.url_contains(partial_url))

    @logging_decorator
    def is_element_visible(
            self, locator: Locator, timeout: float | None = None
    ) -> bool:
        """Checks whether an element is visible within the timeout.

        The element must be present in the DOM and displayed. Unlike the
        ``wait_for_*`` methods, this does not raise on failure.

        Args:
            locator: Locator tuple, e.g. ``(By.ID, "login")``.
            timeout: Custom wait time in seconds. Defaults to ``default_timeout``.

        Returns:
            True if the element is visible within the timeout, otherwise False.
        """
        try:
            self._wait(timeout).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    @logging_decorator
    def is_element_not_visible(
            self, locator: Locator, timeout: float | None = None
    ) -> bool:
        """Checks whether an element is not visible within the timeout.

        An element counts as not visible if it is hidden or removed from the
        DOM. Unlike the ``wait_for_*`` methods, this does not raise on failure.

        Args:
            locator: Locator tuple, e.g. ``(By.CSS_SELECTOR, ".spinner")``.
            timeout: Custom wait time in seconds. Defaults to ``default_timeout``.

        Returns:
            True if the element is hidden or absent within the timeout,
            otherwise False.
        """
        try:
            self._wait(timeout).until(EC.invisibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    @logging_decorator
    def wait_for_child_presence(
            self,
            parent: WebElement,
            child_locator: Locator,
            timeout: float | None = None,
    ) -> WebElement:
        """Waits for a child element to be present inside a parent element.

        The child does not need to be visible.

        Args:
            parent: Parent WebElement to search within.
            child_locator: Locator tuple of the child, e.g. ``(By.CSS_SELECTOR, ".name")``.
                XPath locators must be relative, e.g. ``".//p"``.
            timeout: Custom wait time in seconds. Defaults to ``default_timeout``.

        Returns:
            The located child WebElement.

        Raises:
            TimeoutException: If the child is not present within the timeout.
        """
        return self._wait(timeout).until(
            lambda _: parent.find_element(*child_locator),
            message=f"Child element {child_locator} not present in parent.",
        )

    @logging_decorator
    def wait_for_child_visibility(
            self,
            parent: WebElement,
            child_locator: Locator,
            timeout: float | None = None,
    ) -> WebElement | bool:
        """Waits for a child element inside a parent element to be visible.

        Args:
            parent: Parent WebElement to search within.
            child_locator: Locator tuple of the child. XPath locators must be
                relative, e.g. ``".//p"``.
            timeout: Custom wait time in seconds. Defaults to ``default_timeout``.

        Returns:
            The visible child WebElement.

        Raises:
            TimeoutException: If the child is not visible within the timeout.
        """

        def _child_is_visible(_: WebDriver) -> WebElement | bool:
            child = parent.find_element(*child_locator)
            return child if child.is_displayed() else False

        return self._wait(timeout).until(
            _child_is_visible,
            message=f"Child element {child_locator} not visible in parent.",
        )

    @logging_decorator
    def wait_for_presence_of_all_children(
            self,
            parent: WebElement,
            child_locator: Locator,
            timeout: float | None = None,
    ) -> list[WebElement]:
        """Waits for at least one matching child to be present inside a parent.

        Args:
            parent: Parent WebElement to search within.
            child_locator: Locator tuple matching one or more children.
            timeout: Custom wait time in seconds. Defaults to ``default_timeout``.

        Returns:
            A list of the located child WebElements.

        Raises:
            TimeoutException: If no matching child is present within the timeout.
        """
        return self._wait(timeout).until(
            lambda _: parent.find_elements(*child_locator) or False,
            message=f"No child elements {child_locator} present in parent.",
        )

    @logging_decorator
    def wait_for_visibility_of_all_children(
            self,
            parent: WebElement,
            child_locator: Locator,
            timeout: float | None = None,
    ) -> list[WebElement] | bool:
        """Waits for all matching children inside a parent to be visible.

        Args:
            parent: Parent WebElement to search within.
            child_locator: Locator tuple matching one or more children.
            timeout: Custom wait time in seconds. Defaults to ``default_timeout``.

        Returns:
            A list of the visible child WebElements.

        Raises:
            TimeoutException: If not all children are visible within the timeout.
        """

        def _all_children_visible(_: WebDriver) -> list[WebElement] | bool:
            children = parent.find_elements(*child_locator)
            if children and all(child.is_displayed() for child in children):
                return children
            return False

        return self._wait(timeout).until(
            _all_children_visible,
            message=f"Not all child elements {child_locator} visible in parent.",
        )
