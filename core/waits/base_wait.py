"""Shared plumbing for every wait class: driver, timeouts, WebDriverWait."""
from collections.abc import Callable

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait


class BaseWait:
    """Holds the driver and timeout policy used by all wait classes.

    Timeout precedence: per-call ``timeout`` > ``default_timeout`` > class default.

    Attributes:
        default_timeout: Default wait time in seconds.
        poll_frequency: Seconds between condition checks.
    """

    DEFAULT_TIMEOUT: float = 10
    POLL_FREQUENCY: float = 0.5

    def __init__(
        self,
        driver: WebDriver,
        default_timeout: float = DEFAULT_TIMEOUT,
        poll_frequency: float = POLL_FREQUENCY,
    ) -> None:
        self._driver = driver
        self.default_timeout = default_timeout
        self.poll_frequency = poll_frequency

    def _effective_timeout(self, timeout: float | None) -> float:
        return timeout if timeout is not None else self.default_timeout

    def _wait(self, timeout: float | None = None) -> WebDriverWait:
        return WebDriverWait(
            self._driver,
            self._effective_timeout(timeout),
            poll_frequency=self.poll_frequency,
        )

    def _until(self, condition: Callable, timeout: float | None, description: str):
        """Runs ``condition`` and raises TimeoutException with a clear message."""
        seconds = self._effective_timeout(timeout)
        return self._wait(timeout).until(
            condition, message=f"{description} not met within {seconds}s."
        )

    def wait_until(
        self, condition: Callable, timeout: float | None = None, message: str = "Custom condition"
    ):
        """Escape hatch for one-off conditions so tests never build WebDriverWait.

        Args:
            condition: Callable taking the driver, or an expected_conditions object.
            timeout: Custom wait time in seconds.
            message: Description used in the TimeoutException message.
        """
        return self._until(condition, timeout, message)
