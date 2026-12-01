"""Shared type aliases for page objects."""

from typing import TypeAlias

# A Selenium locator, e.g. (By.ID, "Women") or (By.CSS_SELECTOR, ".brands-name a")
Locator: TypeAlias = tuple[str, str]