from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class OverviewPage(BasePage):
    PAGE_TITLE = (By.CLASS_NAME, "title")
    CART_ITEMS = (By.CSS_SELECTOR, ".cart_list .cart_item")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")
    PRODUCT_QUANTITIES = (By.CLASS_NAME, "cart_quantity")
    SUBTOTAL_LABEL = (By.CSS_SELECTOR, "[data-test='subtotal-label']")
    TAX_LABEL = (By.CSS_SELECTOR, "[data-test='tax-label']")
    TOTAL_LABEL = (By.CSS_SELECTOR, "[data-test='total-label']")
    FINISH_BUTTON = (By.ID, "finish")
    CANCEL_BUTTON = (By.ID, "cancel")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    COMPLETE_TEXT = (By.CLASS_NAME, "complete-text")
    BACK_HOME_BUTTON = (By.ID, "back-to-products")

    def wait_for_load(self):
        self.wait_for_url("checkout-step-two.html")
        self.find_visible(self.SUBTOTAL_LABEL)
        return self

    def get_page_title(self):
        return self.get_text(self.PAGE_TITLE).strip()

    def get_product_data(self):
        products = []
        for item in self.driver.find_elements(*self.CART_ITEMS):
            price_text = item.find_element(*self.PRODUCT_PRICES).text
            products.append(
                {
                    "name": item.find_element(*self.PRODUCT_NAMES).text,
                    "price": self._parse_money(price_text),
                    "quantity": int(item.find_element(*self.PRODUCT_QUANTITIES).text),
                }
            )
        return products

    def get_product_names(self):
        return [product["name"] for product in self.get_product_data()]

    def get_item_subtotal(self):
        return self._parse_money(self.get_text(self.SUBTOTAL_LABEL))

    def get_tax(self):
        return self._parse_money(self.get_text(self.TAX_LABEL))

    def get_total(self):
        return self._parse_money(self.get_text(self.TOTAL_LABEL))

    def click_finish(self):
        self.click_until(
            self.FINISH_BUTTON, EC.url_contains("checkout-complete.html")
        )
        self.pause()
        return self

    def click_cancel(self):
        self.click_until(self.CANCEL_BUTTON, EC.url_contains("inventory.html"))
        return self

    def cancel_checkout(self):
        from pages.inventory_page import InventoryPage

        self.click_cancel()
        return InventoryPage(self.driver).wait_for_load()

    def wait_for_order_complete(self):
        self.wait_for_url("checkout-complete.html")
        self.find_visible(self.COMPLETE_HEADER)
        return self

    def get_complete_header(self):
        return self.get_text(self.COMPLETE_HEADER).strip()

    def get_complete_text(self):
        return self.get_text(self.COMPLETE_TEXT).strip()

    def back_home(self):
        from pages.inventory_page import InventoryPage

        self.click_until(
            self.BACK_HOME_BUTTON, EC.url_contains("inventory.html")
        )
        return InventoryPage(self.driver).wait_for_load()

    @staticmethod
    def _parse_money(text):
        return float(text.split("$")[1])
