import logging

from selenium.webdriver.common.by import By

from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class ProductViewLocator:
    """Locators for the individual product details page."""

    PRODUCT_DETAILS = (By.CLASS_NAME, "product-details")

    PRODUCT_IMAGE = (
        By.CSS_SELECTOR,
        ".product-details .view-product img",
    )

    PRODUCT_INFORMATION = (
        By.CLASS_NAME,
        "product-information",
    )

    PRODUCT_NAME = (
        By.CSS_SELECTOR,
        ".product-information h2",
    )

    PRODUCT_CATEGORY = (
        By.CSS_SELECTOR,
        ".product-information p",
    )

    PRODUCT_PRICE = (
        By.CSS_SELECTOR,
        ".product-information span span",
    )

    QUANTITY = (By.ID, "quantity")

    PRODUCT_ID = (By.ID, "product_id")

    ADD_TO_CART = (
        By.CSS_SELECTOR,
        ".product-information button.cart",
    )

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
    """Page object for an individual product details page."""

    def __init__(self, driver) -> None:
        """Initialize the product details page.

        Args:
            driver: Selenium WebDriver instance used to interact with
                the product details page.
        """
        super().__init__(driver)


    @property
    def name(self) -> str:
        """Return the product name.

        Returns:
            Name of the currently displayed product.
        """
        return self.locate_element(
            ProductViewLocator.PRODUCT_NAME
        ).text.strip()

    @property
    def price(self) -> int:
        """Return the product price.

        Returns:
            Product price as an integer.
        """
        price_element = self.locate_element(
            ProductViewLocator.PRODUCT_PRICE
        )

        return int(
            price_element.text.replace("Rs.", "").strip()
        )

    @property
    def product_id(self) -> int:
        """Return the ID of the currently displayed product.

        Returns:
            Product ID as an integer.
        """
        product_id_element = self.locate_element(
            ProductViewLocator.PRODUCT_ID
        )
        product_id = product_id_element.get_attribute("value")
        if product_id:
            return int(product_id)
        else:
            return None

    @property
    def category(self) -> str:
        """Return the product category text.

        Returns:
            Category information displayed for the product.
        """
        category_element = self.locate_element(
            ProductViewLocator.PRODUCT_CATEGORY
        )

        return category_element.text.strip()

    @property
    def availability(self) -> str:
        """Return the product availability information.

        Returns:
            Availability information such as ``In Stock``.
        """
        return self.locate_element(
            ProductViewLocator.AVAILABILITY
        ).text.strip()

    @property
    def condition(self) -> str:
        """Return the product condition.

        Returns:
            Product condition such as ``New``.
        """
        return self.locate_element(
            ProductViewLocator.CONDITION
        ).text.strip()

    @property
    def brand(self) -> str:
        """Return the product brand.

        Returns:
            Product brand name.
        """
        return self.locate_element(
            ProductViewLocator.BRAND
        ).text.strip()

    def set_quantity(self, quantity: int) -> None:
        """Set the quantity for the product.

        Args:
            quantity: Number of product units to add to the cart.

        Raises:
            ValueError: If quantity is less than one.
        """
        if quantity < 1:
            raise ValueError("Product quantity must be at least 1.")

        quantity_element = self.locate_element(
            ProductViewLocator.QUANTITY
        )

        quantity_element.clear()
        quantity_element.send_keys(str(quantity))

    def add_to_cart(self) -> None:
        """Add the currently displayed product to the shopping cart."""
        logger.info(
            "Adding product '%s' to cart from product details page.",
            self.name,
        )

        self.click_element(
            ProductViewLocator.ADD_TO_CART
        )

    def write_review(
            self,
            name: str,
            email: str,
            review: str,
    ) -> None:
        """Submit a review for the current product.

        Args:
            name: Name of the reviewer.
            email: Email address of the reviewer.
            review: Review text to submit.
        """
        self.enter_text(
            ProductViewLocator.REVIEW_NAME,
            name,
        )

        self.enter_text(
            ProductViewLocator.REVIEW_EMAIL,
            email,
        )

        self.enter_text(
            ProductViewLocator.REVIEW_TEXT,
            review,
        )

        self.click_element(
            ProductViewLocator.REVIEW_SUBMIT
        )

    def is_review_submitted(self) -> bool:
        """Check whether the review submission was successful.

        Returns:
            True if the review success message is displayed.
        """

        return self.wait.is_element_visible(
            ProductViewLocator.REVIEW_SUCCESS
        )