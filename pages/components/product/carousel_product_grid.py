from selenium.webdriver.remote.webdriver import WebDriver

from core.alias import Locator
from core.waits import Waits
from pages.components.carousel import Carousel
from pages.components.product.product_grid import DEFAULT_TILE, ProductGrid
from pages.components.product.product_tile import ProductTile


class CarouselProductGrid(ProductGrid):
    """Product grid whose tiles are spread across carousel slides."""

    def __init__(
        self,
        driver: WebDriver,
        root: Locator,
        carousel: Carousel,
        tile: Locator = DEFAULT_TILE,
        waits: Waits | None = None,
    ) -> None:
        super().__init__(driver, root, tile, waits=waits)
        self._carousel = carousel

    def get_tile(self, index: int) -> ProductTile:
        tile = super().get_tile(index)  # same IndexError contract as the parent
        slide_index = self._carousel.slide_index_of(tile.product_tile_element)
        self._carousel.go_to_slide(slide_index)
        return tile
