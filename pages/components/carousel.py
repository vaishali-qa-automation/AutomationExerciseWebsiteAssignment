import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement

from core.alias import Locator
from core.waits import Waits
from pages.base.base_component import BaseComponent

logger = logging.getLogger(__name__)

# Carousel roots. Everything inside is found relative to the root.
HOME_SLIDER: Locator = (By.ID, "slider-carousel")
RECOMMENDED_CAROUSEL: Locator = (By.ID, "recommended-item-carousel")


class Carousel(BaseComponent):
    """A Bootstrap carousel component, identified by its root locator."""

    _SLIDES = (By.CSS_SELECTOR, ".carousel-inner .item")
    _NEXT = (By.CSS_SELECTOR, "a[data-slide='next']")
    _PREVIOUS = (By.CSS_SELECTOR, "a[data-slide='prev']")
    _INDICATORS = (By.CSS_SELECTOR, ".carousel-indicators li")
    _SLIDE_ANCESTOR_XPATH = (
        "./ancestor::div[contains(concat(' ', normalize-space(@class), ' '), ' item ')][1]"
    )

    def __init__(
        self,
        driver: WebDriver,
        root: Locator,
        transition_timeout: float = 5,
        waits: Waits | None = None,
    ) -> None:
        super().__init__(driver, root=root, waits=waits)
        self._transition_timeout = transition_timeout

    # ---- state ----
    def slide_count(self) -> int:
        return len(self.find_present(self._SLIDES))

    def indicator_count(self) -> int:
        """Number of indicators; 0 when the carousel has none."""
        return self.count(self._INDICATORS)

    def get_active_slide_index(self) -> int | None:
        """Zero-based index of the active slide, or None if none is active."""
        for index, slide in enumerate(self.find_present(self._SLIDES)):
            if "active" in slide.get_attribute("class").split():
                return index
        return None

    def slide_index_of(self, element: WebElement) -> int:
        """Index of the slide that contains the given element."""
        slide = element.find_element(By.XPATH, self._SLIDE_ANCESTOR_XPATH)
        return self.find_present(self._SLIDES).index(slide)

    # ---- actions ----
    def click_next_slide(self) -> None:
        self._move(self._NEXT)

    def click_previous_slide(self) -> None:
        self._move(self._PREVIOUS)

    def go_to_slide(self, target: int) -> None:
        """Move to the slide at ``target`` (zero-based)."""
        count = self.slide_count()
        if not 0 <= target < count:
            raise IndexError(f"Slide {target} is out of range. Found {count} slide(s).")

        current = self.get_active_slide_index()
        if current is None:
            raise RuntimeError("Carousel has no active slide.")

        step = self.click_next_slide if target > current else self.click_previous_slide
        for _ in range(abs(target - current)):
            step()

    def pause(self) -> None:
        """Stop Bootstrap auto-rotation (data-ride='carousel'). Needs jQuery on the page."""
        self._driver.execute_script("jQuery(arguments[0]).carousel('pause');", self.root_element())

    def _move(self, button: Locator) -> None:
        previous = self.get_active_slide_index()
        self.click(button)
        # Bootstrap swaps the 'active' class only when the transition ends
        self._waits.element.wait_until(
            lambda _: self.get_active_slide_index() not in (None, previous),
            timeout=self._transition_timeout,
            message="Active slide change",
        )
