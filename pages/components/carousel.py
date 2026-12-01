import logging
from dataclasses import dataclass

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage
from utilities.alias import Locator

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class CarouselLocators:
    """Locators for one Bootstrap carousel instance."""

    root: Locator
    slides: Locator
    active_slide: Locator
    next_button: Locator
    previous_button: Locator
    indicators: Locator | None = None  # not every carousel has indicators

    @classmethod
    def for_id(cls, carousel_id: str, *, has_indicators: bool = False) -> "CarouselLocators":
        base = f"#{carousel_id}"
        return cls(
            root=(By.ID, carousel_id),
            slides=(By.CSS_SELECTOR, f"{base} .carousel-inner .item"),
            active_slide=(By.CSS_SELECTOR, f"{base} .carousel-inner .item.active"),
            next_button=(By.CSS_SELECTOR, f"{base} a[data-slide='next']"),
            previous_button=(By.CSS_SELECTOR, f"{base} a[data-slide='prev']"),
            indicators=(
                (By.CSS_SELECTOR, f"{base} .carousel-indicators li")
                if has_indicators
                else None
            ),
        )


HOME_SLIDER = CarouselLocators.for_id("slider-carousel", has_indicators=True)
RECOMMENDED_CAROUSEL = CarouselLocators.for_id("recommended-item-carousel")


class Carousel(BasePage):
    """A Bootstrap carousel component, configured by its locators."""

    def __init__(self, driver: WebDriver, locators: CarouselLocators, timeout: float = 5) -> None:
        super().__init__(driver)
        self._loc = locators
        self._timeout = timeout

    def is_visible(self) -> bool:
        return self.wait.is_element_visible(self._loc.root)

    def slide_count(self) -> int:
        return len(self.locate_present_elements(self._loc.slides))

    def get_active_slide_index(self) -> int | None:
        """Zero-based index of the active slide, or None if none is active."""
        for index, slide in enumerate(self.locate_present_elements(self._loc.slides)):
            if "active" in slide.get_attribute("class").split():
                return index
        return None

    def indicator_count(self) -> int:
        if self._loc.indicators is None:
            return 0
        return len(self.locate_present_elements(self._loc.indicators))

    def slide_index_of(self, element: WebElement) -> int:
        """Index of the slide that contains the given element."""
        slide = element.find_element(
            By.XPATH,
            "./ancestor::div[contains(concat(' ', normalize-space(@class), ' '), ' item ')][1]",
        )
        return self.locate_present_elements(self._loc.slides).index(slide)

    def click_next_slide(self) -> None:
        self._move(self._loc.next_button)

    def click_previous_slide(self) -> None:
        self._move(self._loc.previous_button)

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
        root = self.locate_present_elements(self._loc.root)
        self.driver.execute_script("jQuery(arguments[0]).carousel('pause');", root)

    def _move(self, button: Locator) -> None:
        previous = self.get_active_slide_index()
        self.click_element(self.locate_element(button))
        # Bootstrap swaps the 'active' class only when the transition ends
        WebDriverWait(self.driver, self._timeout).until(
            lambda _: self.get_active_slide_index() not in (None, previous)
        )