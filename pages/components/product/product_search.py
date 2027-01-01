import logging

from selenium.webdriver.common.by import By

from pages.base.base_component import BaseComponent

logger = logging.getLogger(__name__)


class ProductSearchLocator:
    SEARCH_BOX = (By.ID, "search_product")
    SEARCH_CONFIRM = (By.ID, "submit_search")


class ProductSearch(BaseComponent):
    """Product search field. Page-wide (no root); __init__ comes from BaseComponent."""

    def search(self, product_name: str) -> None:
        """Search for a product using the product search field.

        Args:
            product_name: Product name or search text to enter.
        """
        logger.info("Searching for product: %s", product_name)

        self.type_text(ProductSearchLocator.SEARCH_BOX, product_name)
        self.click(ProductSearchLocator.SEARCH_CONFIRM)

        logger.info("Product search submitted for: %s", product_name)
