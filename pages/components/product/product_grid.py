from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement

from core.alias import Locator
from core.waits import Waits
from pages.base.base_component import BaseComponent
from pages.components.product.product_tile import ProductTile

DEFAULT_TILE: Locator = (By.CSS_SELECTOR, ".product-image-wrapper")


class ProductGrid(BaseComponent):
    """A scoped collection of product tiles inside a given container."""

    def __init__(
        self,
        driver: WebDriver,
        root: Locator,
        tile: Locator = DEFAULT_TILE,
        waits: Waits | None = None,
    ) -> None:
        super().__init__(driver, root=root, waits=waits)
        self._tile = tile

    def _tile_elements(self) -> list[WebElement]:
        # Re-find every time. Never cache, to avoid StaleElementReferenceException.
        return self.root_element().find_elements(*self._tile)

    def tile_count(self) -> int:
        """Number of tiles; 0 when there are none (does not wait for tiles)."""
        return self.count(self._tile)

    def get_tile(self, index: int) -> ProductTile:
        tiles = self._tile_elements()
        if not 0 <= index < len(tiles):
            raise IndexError(f"Tile index {index} out of range. Found {len(tiles)} tile(s).")
        return ProductTile(self._driver, tiles[index], waits=self._waits)

    def get_all_tiles(self) -> list[ProductTile]:
        return [ProductTile(self._driver, el, waits=self._waits) for el in self._tile_elements()]
