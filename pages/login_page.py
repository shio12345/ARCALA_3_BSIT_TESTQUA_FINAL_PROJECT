from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from config.config import Config
from pages.base_page import BasePage


class LoginPage(BasePage):
    LOGO = (By.CLASS_NAME, "login_logo")
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "[data-test='login-button']")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def wait_for_load(self):
        self.find_visible(self.USERNAME_INPUT)
        return self

    def open(self):
        super().open(Config.BASE_URL)
        return self.wait_for_load()

    def get_logo_text(self):
        return self.get_text(self.LOGO).strip()

    def get_login_button_text(self):
        button = self.find_visible(self.LOGIN_BUTTON)
        return (button.get_attribute("value") or button.text).strip()

    def get_username_placeholder(self):
        return self.find_visible(self.USERNAME_INPUT).get_attribute("placeholder")

    def get_password_placeholder(self):
        return self.find_visible(self.PASSWORD_INPUT).get_attribute("placeholder")

    def get_password_input_type(self):
        return self.find_visible(self.PASSWORD_INPUT).get_attribute("type")

    def enter_username(self, username):
        self.type_text(self.USERNAME_INPUT, username)
        self.pause()
        return self

    def enter_password(self, password):
        self.type_text(self.PASSWORD_INPUT, password)
        self.pause()
        return self

    def click_login(self):
        self.click_until(
            self.LOGIN_BUTTON,
            EC.any_of(
                EC.url_contains("inventory.html"),
                EC.visibility_of_element_located(self.ERROR_MESSAGE),
            ),
        )
        self.pause()
        return self

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
        return self

    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE).strip()

    def wait_for_successful_login(self):
        return self.wait_for_url("inventory.html")
