from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement

from core.waits import Waits
from pages.base.base_component import BaseComponent


class CartProductLocators:
    """Locators relative to one product row."""

    NAME = (By.CSS_SELECTOR, ".cart_description h4 a")
    CATEGORY = (By.CSS_SELECTOR, ".cart_description p")
    PRICE = (By.CSS_SELECTOR, ".cart_price p")
    QUANTITY = (By.CSS_SELECTOR, ".cart_quantity button")
    TOTAL = (By.CSS_SELECTOR, ".cart_total_price")
    DELETE = (By.CSS_SELECTOR, ".cart_quantity_delete")


def _rupees(text: str) -> int:
    return int(text.replace("Rs.", "").strip())


class CartProduct(BaseComponent):
    """A single product row (cart page or checkout order review).

    A row is one of many identical elements, so it is identified by its
    WebElement. Get it from the page and use it right away.
    """

    def __init__(
        self, driver: WebDriver, product_element: WebElement, waits: Waits | None = None
    ) -> None:
        super().__init__(driver, root=product_element, waits=waits)
        self.product_element = product_element

    @classmethod
    def at(
        cls, driver: WebDriver, rows: list[WebElement], index: int, waits: Waits | None = None
    ) -> "CartProduct":
        """Row at ``index`` from ``rows``.

        Raises:
            IndexError: If ``index`` is outside the available rows.
        """
        if not 0 <= index < len(rows):
            raise IndexError(f"Product index {index} is out of range. Found {len(rows)} product(s).")
        return cls(driver, rows[index], waits=waits)

    @property
    def name(self) -> str:
        return self.text_of(CartProductLocators.NAME)

    @property
    def category(self) -> str:
        return self.text_of(CartProductLocators.CATEGORY)

    @property
    def price(self) -> int:
        """Unit price without the currency prefix."""
        return _rupees(self.text_of(CartProductLocators.PRICE))

    @property
    def quantity(self) -> int:
        return int(self.text_of(CartProductLocators.QUANTITY))

    @property
    def total(self) -> int:
        """Line total without the currency prefix."""
        return _rupees(self.text_of(CartProductLocators.TOTAL))

    @property
    def product_id(self) -> int | None:
        """Product ID from the row's ``product-<id>`` attribute, or None."""
        row_id = self.product_element.get_attribute("id")
        if row_id and row_id.startswith("product-"):
            return int(row_id.replace("product-", ""))
        return None

    def remove(self) -> None:
        """Click this row's delete button (cart page only)."""
        self.click(CartProductLocators.DELETE)
