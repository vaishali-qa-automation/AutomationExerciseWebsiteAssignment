import logging

from selenium.webdriver.ie.webdriver import WebDriver

from pages.base_page import BasePage
from pages.components.brand_sidebar import BrandSidebar
from pages.components.carousel import HOME_SLIDER, RECOMMENDED_CAROUSEL, Carousel
from pages.components.carousel_product_grid import CarouselProductGrid
from pages.components.cart_modal import CartModalClass
from pages.components.category_sidebar import CategorySidebar
from pages.components.headers_components import HeaderComponentClass
from pages.components.newsletter_subscription import NewsletterSubscription
from pages.components.product_grid import ProductGrid

logger = logging.getLogger(__name__)

from selenium.webdriver.common.by import By


class HomePageLocators:
    """Locators for elements available on the Automation Exercise homepage."""


    FEATURED_ITEMS = (By.CSS_SELECTOR, ".features_items")

    RECOMMENDED_ITEMS = (By.CSS_SELECTOR, "#recommended-item-carousel")

    RECOMMENDED_TILE = (
        By.CSS_SELECTOR,
        ".carousel-inner .item .product-image-wrapper",
    )


class HomePageClass(BasePage):
    """Page object for the Automation Exercise homepage."""

    HOME_PAGE_URL = "https://www.automationexercise.com/"

    def __init__(self, driver: WebDriver) -> None:
        """Initialize the homepage page object.

        Args:
            driver: Selenium WebDriver instance used to interact with
                the homepage.
        """
        super().__init__(driver)

        self.slider = Carousel(driver, HOME_SLIDER)
        self._recommended_carousel = Carousel(driver, RECOMMENDED_CAROUSEL)

        self.categories = CategorySidebar(driver)
        self.brands = BrandSidebar(driver)
        self.cart_modal = CartModalClass(driver)
        self.header_component = HeaderComponentClass(driver)
        self.subscription = NewsletterSubscription(driver)

        self.featured = ProductGrid(driver, HomePageLocators.FEATURED_ITEMS)
        self.recommended = CarouselProductGrid(
            driver,
            root=HomePageLocators.RECOMMENDED_ITEMS,
            carousel=self._recommended_carousel,
            tile=HomePageLocators.RECOMMENDED_TILE,
        )


    def navigate_to_home_page(self) -> None:
        """Navigate to the Automation Exercise homepage.

        Navigates directly to the homepage URL and waits until the
        expected URL is loaded.
        """
        logger.info(f"Navigating to homepage: {self.HOME_PAGE_URL}")

        self.navigate(self.HOME_PAGE_URL)

        logger.info("Successfully navigated to homepage.")

    def pause_recommended_rotation(self) -> None:
        """Stop auto-rotation so recommended tiles stay where the test put them."""
        self._recommended_carousel.pause()