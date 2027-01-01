import logging

from selenium.webdriver.common.by import By

from pages.base.base_page import BasePage

logger = logging.getLogger(__name__)


class ProductViewLocator:
    """Locators for the individual product details page."""

    PRODUCT_DETAILS = (By.CLASS_NAME, "product-details")
    PRODUCT_IMAGE = (By.CSS_SELECTOR, ".product-details .view-product img")
    PRODUCT_INFORMATION = (By.CLASS_NAME, "product-information")
    PRODUCT_NAME = (By.CSS_SELECTOR, ".product-information h2")
    PRODUCT_CATEGORY = (By.CSS_SELECTOR, ".product-information p")
    PRODUCT_PRICE = (By.CSS_SELECTOR, ".product-information span span")

    QUANTITY = (By.ID, "quantity")
    PRODUCT_ID = (By.ID, "product_id")
    ADD_TO_CART = (By.CSS_SELECTOR, ".product-information button.cart")

    AVAILABILITY = (
        By.XPATH,
        "//div[@class='product-information']//b[normalize-space()='Availability:']/parent::p",
    )
    CONDITION = (
        By.XPATH,
        "//div[@class='product-information']//b[normalize-space()='Condition:']/parent::p",
    )
    BRAND = (
        By.XPATH,
        "//div[@class='product-information']//b[normalize-space()='Brand:']/parent::p",
    )

    REVIEW_NAME = (By.ID, "name")
    REVIEW_EMAIL = (By.ID, "email")
    REVIEW_TEXT = (By.ID, "review")
    REVIEW_SUBMIT = (By.ID, "button-review")
    REVIEW_SUCCESS = (By.CSS_SELECTOR, "#review-section .alert-success")


class ProductViewPage(BasePage):
    """Page object for an individual product details page.

    Uses BasePage's constructor ``(driver, waits=None)`` unchanged.
    """

    @property
    def name(self) -> str:
        """Name of the currently displayed product."""
        return self.text_of(ProductViewLocator.PRODUCT_NAME).strip()

    @property
    def price(self) -> int:
        """Product price as an integer."""
        return int(self.text_of(ProductViewLocator.PRODUCT_PRICE).replace("Rs.", "").strip())

    @property
    def product_id(self) -> int | None:
        """ID of the currently displayed product, or None if unavailable."""
        value = self.find(ProductViewLocator.PRODUCT_ID).get_attribute("value")
        return int(value) if value else None

    @property
    def category(self) -> str:
        """Category information displayed for the product."""
        return self.text_of(ProductViewLocator.PRODUCT_CATEGORY).strip()

    @property
    def availability(self) -> str:
        """Availability information such as ``In Stock``."""
        return self.text_of(ProductViewLocator.AVAILABILITY).strip()

    @property
    def condition(self) -> str:
        """Product condition such as ``New``."""
        return self.text_of(ProductViewLocator.CONDITION).strip()

    @property
    def brand(self) -> str:
        """Product brand name."""
        return self.text_of(ProductViewLocator.BRAND).strip()

    def set_quantity(self, quantity: int) -> None:
        """Set the quantity for the product.

        Args:
            quantity: Number of product units to add to the cart.

        Raises:
            ValueError: If quantity is less than one.
        """
        if quantity < 1:
            raise ValueError("Product quantity must be at least 1.")

        self.type_text(ProductViewLocator.QUANTITY, str(quantity))

    def add_to_cart(self) -> None:
        """Add the currently displayed product to the shopping cart."""
        logger.info("Adding product '%s' to cart from product details page.", self.name)
        self.click(ProductViewLocator.ADD_TO_CART)

    def write_review(self, name: str, email: str, review: str) -> None:
        """Submit a review for the current product.

        Args:
            name: Name of the reviewer.
            email: Email address of the reviewer.
            review: Review text to submit.
        """
        self.type_text(ProductViewLocator.REVIEW_NAME, name)
        self.type_text(ProductViewLocator.REVIEW_EMAIL, email)
        self.type_text(ProductViewLocator.REVIEW_TEXT, review)
        self.click(ProductViewLocator.REVIEW_SUBMIT)

    def is_review_submitted(self) -> bool:
        """True if the review success message is displayed."""
        return self.is_visible(ProductViewLocator.REVIEW_SUCCESS)
