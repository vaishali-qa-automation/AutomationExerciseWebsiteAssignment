from selenium.webdriver.remote.webdriver import WebDriver

from core.navigator import Navigator
from core.waits import Waits
from pages.base.base_component import BaseComponent


class BasePage(BaseComponent):
    """A page is a component with no root plus browser navigation."""

    def __init__(self, driver: WebDriver, waits: Waits | None = None) -> None:
        super().__init__(driver, root=None, waits=waits)
        self._navigator = Navigator(driver, self._waits.page)

    def navigate(self, url: str) -> None:
        self._navigator.open(url)

    def wait_for_url_contains(self, partial_url: str, timeout: float | None = None) -> bool:
        return self._navigator.wait_for_url_contains(partial_url, timeout)
