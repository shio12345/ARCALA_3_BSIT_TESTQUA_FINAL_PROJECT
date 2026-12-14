from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CartPage(BasePage):
    CART_LIST = (By.CLASS_NAME, "cart_list")
    CART_ITEMS = (By.CSS_SELECTOR, ".cart_list .cart_item")
    CART_QUANTITY_LABEL = (By.CLASS_NAME, "cart_quantity_label")
    CART_DESC_LABEL = (By.CLASS_NAME, "cart_desc_label")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")
    PRODUCT_QUANTITIES = (By.CLASS_NAME, "cart_quantity")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    def wait_for_load(self):
        self.wait_for_url("cart.html")
        self.find_visible(self.CART_LIST)
        return self

    def get_product_data(self):
        products = []
        for item in self.driver.find_elements(*self.CART_ITEMS):
            price_text = item.find_element(*self.PRODUCT_PRICES).text
            products.append(
                {
                    "name": item.find_element(*self.PRODUCT_NAMES).text,
                    "price": float(price_text.replace("$", "")),
                    "quantity": int(item.find_element(*self.PRODUCT_QUANTITIES).text),
                }
            )
        return products

    def get_product_names(self):
        return [product["name"] for product in self.get_product_data()]

    def get_product_quantities(self):
        return [product["quantity"] for product in self.get_product_data()]

    def get_cart_item_count(self):
        return len(self.driver.find_elements(*self.CART_ITEMS))

    def remove_product(self, name):
        locator = (
            By.XPATH,
            f"{self._cart_item(name)}//button[contains(@class, 'cart_button')]",
        )
        self.click_until(
            locator,
            lambda browser: name
            not in [e.text for e in browser.find_elements(*self.PRODUCT_NAMES)],
        )
        return self

    def wait_for_item_count(self, expected):
        self.wait.until(
            lambda browser: len(browser.find_elements(*self.CART_ITEMS)) == expected
        )
        return self

    def get_cart_badge_count(self):
        badges = self.driver.find_elements(*self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def continue_shopping(self):
        from pages.inventory_page import InventoryPage

        self.click_until(
            self.CONTINUE_SHOPPING_BUTTON, EC.url_contains("inventory.html")
        )
        return InventoryPage(self.driver).wait_for_load()

    def click_checkout(self):
        self.click_until(
            self.CHECKOUT_BUTTON, EC.url_contains("checkout-step-one.html")
        )
        self.pause()
        return self

    def wait_for_checkout(self):
        return self.wait_for_url("checkout-step-one.html")

    @staticmethod
    def _cart_item(name):
        return (
            "//div[@class='cart_item']"
            f"[.//div[contains(@class, 'inventory_item_name') and normalize-space(text())='{name}']]"
        )
