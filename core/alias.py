"""Shared type aliases for page objects."""

from typing import TypeAlias

from selenium.webdriver.remote.webelement import WebElement

# A Selenium locator, e.g. (By.ID, "Women") or (By.CSS_SELECTOR, ".brands-name a")
Locator: TypeAlias = tuple[str, str]

Scope = Locator | WebElement

__all__ = ["Locator", "Scope"]