from dataclasses import dataclass

from selenium.webdriver.remote.webdriver import WebDriver

from core.waits.base_wait import BaseWait
from core.waits.child_waits import ChildWaits
from core.waits.element_waits import ElementWaits
from core.waits.page_waits import PageWaits

__all__ = ["BaseWait", "ChildWaits", "ElementWaits", "PageWaits", "Waits"]


@dataclass(frozen=True)
class Waits:
    """One shared set of wait classes, so a page and its components use the
    same timeout policy. Pass the same instance down to components."""

    element: ElementWaits
    child: ChildWaits
    page: PageWaits

    @classmethod
    def create(
        cls,
        driver: WebDriver,
        default_timeout: float = BaseWait.DEFAULT_TIMEOUT,
        poll_frequency: float = BaseWait.POLL_FREQUENCY,
    ) -> "Waits":
        args = (driver, default_timeout, poll_frequency)
        return cls(ElementWaits(*args), ChildWaits(*args), PageWaits(*args))