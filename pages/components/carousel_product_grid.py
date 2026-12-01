from selenium.webdriver.remote.webdriver import WebDriver

from pages.components.carousel import Carousel
from pages.components.product_grid import DEFAULT_TILE, ProductGrid
from pages.components.product_tile import ProductTile
from utilities.alias import Locator


class CarouselProductGrid(ProductGrid):
    """Product grid whose tiles are spread across carousel slides."""

    def __init__(
        self,
        driver: WebDriver,
        root: Locator,
        carousel: Carousel,
        tile: Locator = DEFAULT_TILE,
    ) -> None:
        super().__init__(driver, root, tile)
        self._carousel = carousel

    def get_tile(self, index: int) -> ProductTile:
        tile = super().get_tile(index)  # same IndexError contract as the parent
        slide_index = self._carousel.slide_index_of(tile.product_tile_element)
        self._carousel.go_to_slide(slide_index)
        return tile