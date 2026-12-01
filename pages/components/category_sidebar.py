import logging
from enum import Enum

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from pages.base_page import BasePage
from utilities.alias import Locator

logger = logging.getLogger(__name__)



class CategoryType(str, Enum):
    """Top-level product categories. Values match the element IDs."""

    WOMEN = "Women"
    MEN = "Men"
    KIDS = "Kids"

    @classmethod
    def parse(cls, value: "CategoryType | str") -> "CategoryType":
        """Accept an enum member or a case-insensitive string."""
        if isinstance(value, cls):
            return value
        for member in cls:
            if member.value.lower() == str(value).strip().lower():
                return member
        valid = ", ".join(m.value for m in cls)
        raise ValueError(f"Unknown category '{value}'. Valid options: {valid}")


class CategoryLocators:
    PANEL = (By.CSS_SELECTOR, "#accordian.category-products")

    @staticmethod
    def group_header(group_id: str) -> Locator:
        return By.CSS_SELECTOR, f"a[data-toggle='collapse'][href='#{group_id}']"

    @staticmethod
    def expanded_group(group_id: str) -> Locator:
        # Bootstrap 3 adds "in" once the collapse animation has finished
        return By.CSS_SELECTOR, f"#{group_id}.collapse.in"

    @staticmethod
    def sub_category_link(group_id: str, name: str) -> Locator:
        return By.XPATH, f"//div[@id='{group_id}']//a[normalize-space()='{name}']"


class CategorySidebar(BasePage):
    """Category filter panel on the products page."""

    def __init__(self, driver: WebDriver) -> None:
        super().__init__(driver)

    def is_visible(self) -> bool:
        return self.wait.is_element_visible(CategoryLocators.PANEL)

    def _is_expanded(self, group_id: str) -> bool:
        # Instant check, no explicit wait
        return bool(self.driver.find_elements(*CategoryLocators.expanded_group(group_id)))

    def _expand(self, category_type: CategoryType) -> None:
        group_id = category_type.value
        if self._is_expanded(group_id):
            return
        self.click_element(CategoryLocators.group_header(group_id))
        # Wait for the animation to finish, not just for the class change
        self.wait.is_element_visible(CategoryLocators.expanded_group(group_id))

    def select(self, category_type: CategoryType | str, category: str) -> None:
        """Select a sub-category under a parent category.

        Raises:
            ValueError: If the parent or sub-category is invalid or empty.
        """
        parent = CategoryType.parse(category_type)
        name = (category or "").strip()
        if not name:
            raise ValueError("Category cannot be empty.")

        logger.info("Selecting category: %s > %s", parent.value, name)

        self._expand(parent)
        self.click_element(CategoryLocators.sub_category_link(parent.value, name))

        logger.info("Clicked product category: %s > %s", parent.value, name)