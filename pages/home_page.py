import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from core.waits import Waits
from pages.base.base_page import BasePage
from pages.components.carousel import HOME_SLIDER, RECOMMENDED_CAROUSEL, Carousel
from pages.components.cart_modal import CartModal
from pages.components.category_sidebar import CategorySidebar
from pages.components.headers_components import HeaderComponentClass
from pages.components.newsletter_subscription import NewsletterSubscription
from pages.components.product.brand_sidebar import BrandSidebar
from pages.components.product.carousel_product_grid import CarouselProductGrid
from pages.components.product.product_grid import ProductGrid

logger = logging.getLogger(__name__)


class HomePageLocators:
    """Locators for elements available on the Automation Exercise homepage."""

    FEATURED_ITEMS = (By.CSS_SELECTOR, ".features_items")
    RECOMMENDED_TILE = (By.CSS_SELECTOR, ".carousel-inner .item .product-image-wrapper")


class HomePageClass(BasePage):
    """Page object for the Automation Exercise homepage."""

    HOME_PAGE_URL = "https://www.automationexercise.com/"

    def __init__(self, driver: WebDriver, waits: Waits | None = None) -> None:
        """Initialize the homepage page object.

        Args:
            driver: Selenium WebDriver instance.
            waits: Optional shared waits. Every component on the page uses
                the same instance, so one timeout policy covers the page.
        """
        super().__init__(driver, waits=waits)
        shared = self._waits

        self.slider = Carousel(driver, HOME_SLIDER, waits=shared)
        self.recommended_carousel = Carousel(driver, RECOMMENDED_CAROUSEL, waits=shared)

        self.categories = CategorySidebar(driver, waits=shared)
        self.brands = BrandSidebar(driver, waits=shared)
        self.cart_modal = CartModal(driver, waits=shared)
        self.header_component = HeaderComponentClass(driver, waits=shared)
        self.subscription = NewsletterSubscription(driver, waits=shared)

        self.featured = ProductGrid(driver, HomePageLocators.FEATURED_ITEMS, waits=shared)
        self.recommended = CarouselProductGrid(
            driver,
            root=RECOMMENDED_CAROUSEL,
            carousel=self.recommended_carousel,
            tile=HomePageLocators.RECOMMENDED_TILE,
            waits=shared,
        )

    def navigate_to_home_page(self) -> None:
        """Navigate to the Automation Exercise homepage."""
        logger.info("Navigating to homepage: %s", self.HOME_PAGE_URL)
        self.navigate(self.HOME_PAGE_URL)
        logger.info("Successfully navigated to homepage.")
