from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement

from pages.base_page import BasePage
from pages.components.product_tile import ProductTile
from utilities.alias import Locator

DEFAULT_TILE: Locator = (By.CSS_SELECTOR, ".product-image-wrapper")


class ProductGrid(BasePage):
    """A scoped collection of product tiles inside a given container."""

    def __init__(self, driver, root: Locator, tile: Locator = DEFAULT_TILE) -> None:
        super().__init__(driver)
        self._root = root
        self._tile = tile

    def _tile_elements(self) -> list[WebElement]:
        # Re-find every time. Never cache, to avoid StaleElementReferenceException.
        container = self.locate_element(self._root)
        return container.find_elements(*self._tile)

    def count(self) -> int:
        return len(self._tile_elements())

    def get_tile(self, index: int) -> ProductTile:
        tiles = self._tile_elements()
        if not 0 <= index < len(tiles):
            raise IndexError(
                f"Tile index {index} out of range. Found {len(tiles)} tile(s)."
            )
        return ProductTile(self.driver, tiles[index])

    def get_all_tiles(self) -> list[ProductTile]:
        return [ProductTile(self.driver, el) for el in self._tile_elements()]