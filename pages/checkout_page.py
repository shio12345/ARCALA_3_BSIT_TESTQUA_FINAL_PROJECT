from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    PAGE_TITLE = (By.CLASS_NAME, "title")
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    CANCEL_BUTTON = (By.ID, "cancel")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def wait_for_load(self):
        self.wait_for_url("checkout-step-one.html")
        self.find_visible(self.FIRST_NAME_INPUT)
        return self

    def get_page_title(self):
        return self.get_text(self.PAGE_TITLE).strip()

    def enter_first_name(self, first_name):
        self.type_text(self.FIRST_NAME_INPUT, first_name)
        return self

    def enter_last_name(self, last_name):
        self.type_text(self.LAST_NAME_INPUT, last_name)
        return self

    def enter_postal_code(self, postal_code):
        self.type_text(self.POSTAL_CODE_INPUT, postal_code)
        return self

    def fill_customer_info(self, first_name, last_name, postal_code):
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_postal_code(postal_code)
        self.pause()
        return self

    def click_continue(self):
        self.click_until(
            self.CONTINUE_BUTTON,
            EC.any_of(
                EC.url_contains("checkout-step-two.html"),
                EC.visibility_of_element_located(self.ERROR_MESSAGE),
            ),
        )
        return self

    def click_cancel(self):
        self.click_until(self.CANCEL_BUTTON, EC.url_contains("cart.html"))
        return self

    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE).strip()

    def cancel_checkout(self):
        from pages.cart_page import CartPage

        self.click_cancel()
        return CartPage(self.driver).wait_for_load()
