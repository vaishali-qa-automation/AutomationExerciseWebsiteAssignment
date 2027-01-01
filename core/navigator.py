"""Browser-level concerns only: nothing here touches page elements."""
from selenium.webdriver.remote.webdriver import WebDriver

from core.waits.page_waits import PageWaits


class Navigator:
    def __init__(self, driver: WebDriver, page_waits: PageWaits) -> None:
        self._driver = driver
        self._waits = page_waits

    def open(self, url: str) -> None:
        self._driver.get(url)

    def back(self) -> None:
        self._driver.back()

    def refresh(self) -> None:
        self._driver.refresh()

    def wait_for_url_contains(self, partial_url: str, timeout: float | None = None) -> bool:
        return self._waits.wait_for_url_contains(partial_url, timeout)

    def wait_for_url(self, url: str, timeout: float | None = None) -> bool:
        return self._waits.wait_for_url_to_be(url, timeout)

    @property
    def current_url(self) -> str:
        return self._driver.current_url

    @property
    def title(self) -> str:
        return self._driver.title
