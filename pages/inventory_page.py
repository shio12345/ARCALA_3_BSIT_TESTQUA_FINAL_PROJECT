from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    PAGE_TITLE = (By.CLASS_NAME, "title")
    INVENTORY_LIST = (By.CLASS_NAME, "inventory_list")
    INVENTORY_ITEMS = (By.CSS_SELECTOR, ".inventory_list .inventory_item")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_DESCRIPTIONS = (By.CLASS_NAME, "inventory_item_desc")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    MENU_CLOSE_BUTTON = (By.ID, "react-burger-cross-btn")
    ALL_ITEMS_LINK = (By.ID, "inventory_sidebar_link")
    RESET_APP_STATE_LINK = (By.ID, "reset_sidebar_link")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def wait_for_load(self):
        self.find_visible(self.INVENTORY_LIST)
        return self

    def get_page_title(self):
        return self.get_text(self.PAGE_TITLE).strip()

    def get_sort_options(self):
        dropdown = Select(self.find_visible(self.SORT_DROPDOWN))
        return [option.text.strip() for option in dropdown.options]

    def get_product_data(self):
        products = []
        for item in self.driver.find_elements(*self.INVENTORY_ITEMS):
            price_text = item.find_element(*self.PRODUCT_PRICES).text
            products.append(
                {
                    "name": item.find_element(*self.PRODUCT_NAMES).text,
                    "description": item.find_element(*self.PRODUCT_DESCRIPTIONS).text,
                    "price": float(price_text.replace("$", "")),
                }
            )
        return products

    def get_product_names(self):
        return [product["name"] for product in self.get_product_data()]

    def get_product_prices(self):
        return [product["price"] for product in self.get_product_data()]

    def get_product_descriptions(self):
        return [product["description"] for product in self.get_product_data()]

    def count_products(self):
        return len(self.driver.find_elements(*self.INVENTORY_ITEMS))

    def sort_by(self, value):
        Select(self.find_visible(self.SORT_DROPDOWN)).select_by_value(value)
        return self

    def add_product_to_cart(self, name):
        self._click_product_button(name, "Remove")
        self.pause()
        return self

    def remove_product_from_cart(self, name):
        self._click_product_button(name, "Add to cart")
        self.pause()
        return self

    def get_product_button_text(self, name):
        return self.get_text((By.XPATH, f"{self._product_card(name)}//button")).strip()

    def get_cart_badge_count(self):
        badges = self.driver.find_elements(*self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def is_cart_badge_displayed(self):
        return len(self.driver.find_elements(*self.CART_BADGE)) > 0

    def wait_for_cart_badge_count(self, expected):
        if expected == 0:
            self.wait.until(EC.invisibility_of_element_located(self.CART_BADGE))
        else:
            self.wait.until(
                EC.text_to_be_present_in_element(self.CART_BADGE, str(expected))
            )
        return self

    def open_cart(self):
        from pages.cart_page import CartPage

        self.click_until(self.CART_LINK, EC.url_contains("cart.html"))
        return CartPage(self.driver).wait_for_load()

    def open_menu(self):
        self.click_until(
            self.MENU_BUTTON,
            EC.visibility_of_element_located(self.LOGOUT_LINK),
        )
        return self

    def logout(self):
        from pages.login_page import LoginPage

        self.open_menu()
        self.pause()
        self.click_until(
            self.LOGOUT_LINK,
            EC.visibility_of_element_located(LoginPage.USERNAME_INPUT),
        )
        self.pause()
        return LoginPage(self.driver).wait_for_load()

    def _click_product_button(self, name, expected_text):
        locator = (By.XPATH, f"{self._product_card(name)}//button")
        self.click_until(
            locator,
            EC.text_to_be_present_in_element(locator, expected_text),
        )
        return self

    @staticmethod
    def _product_card(name):
        return (
            "//div[@class='inventory_item']"
            f"[.//div[contains(@class, 'inventory_item_name') and normalize-space(text())='{name}']]"
        )
