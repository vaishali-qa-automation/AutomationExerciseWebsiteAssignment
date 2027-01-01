from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from core.waits import Waits
from pages.base.base_component import BaseComponent
from pages.components.cart_product import CartProduct


class OrderReviewLocators:
    """Locators for the order review table. Children are relative to the table."""

    TABLE = (By.ID, "cart_info")  # component root
    PRODUCT_ROWS = (By.CSS_SELECTOR, "tbody tr[id^='product-']")
    TOTAL_AMOUNT = (By.CSS_SELECTOR, "tbody tr:last-child .cart_total_price")


class OrderReview(BaseComponent):
    """The order review table on the checkout page."""

    def __init__(self, driver: WebDriver, waits: Waits | None = None) -> None:
        super().__init__(driver, root=OrderReviewLocators.TABLE, waits=waits)

    def product_count(self) -> int:
        """Number of products listed (non-waiting; may be zero)."""
        return self.count(OrderReviewLocators.PRODUCT_ROWS)

    def get_product(self, index: int = 0) -> CartProduct:
        """Product row at ``index`` (name, price, quantity, total).

        Raises:
            IndexError: If ``index`` is outside the available rows.
        """
        rows = self.elements(OrderReviewLocators.PRODUCT_ROWS)
        return CartProduct.at(self._driver, rows, index, waits=self._waits)

    def total(self) -> int:
        """Order total without the currency prefix."""
        text = self.text_of(OrderReviewLocators.TOTAL_AMOUNT)
        return int(text.replace("Rs.", "").strip())
