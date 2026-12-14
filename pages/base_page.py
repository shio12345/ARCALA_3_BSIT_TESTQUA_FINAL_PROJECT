import time

from selenium.common.exceptions import TimeoutException, WebDriverException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.config import Config


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.EXPLICIT_WAIT)

    def open(self, url):
        self.driver.get(url)
        return self

    def pause(self):
        if Config.ACTION_DELAY:
            time.sleep(Config.ACTION_DELAY)
        return self

    def find_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def click(self, locator):
        self.find_clickable(locator).click()
        return self

    def click_until(self, locator, condition, timeout=None):
        timeout = timeout if timeout is not None else Config.EXPLICIT_WAIT
        deadline = time.monotonic() + timeout
        last_error = None

        while time.monotonic() < deadline:
            try:
                element = WebDriverWait(self.driver, 1).until(
                    EC.element_to_be_clickable(locator)
                )
            except TimeoutException as exc:
                last_error = exc
                continue

            try:
                element.click()
            except WebDriverException as exc:
                last_error = exc
                try:
                    self.driver.execute_script("arguments[0].click();", element)
                except WebDriverException as js_exc:
                    last_error = js_exc

            try:
                WebDriverWait(self.driver, 1).until(condition)
                return self
            except TimeoutException as exc:
                last_error = exc

        raise TimeoutException(
            f"Action on {locator} did not produce the expected result "
            f"within {timeout} seconds"
        ) from last_error

    def type_text(self, locator, text):
        element = self.find_visible(locator)
        element.clear()
        if text:
            element.send_keys(text)
        return self

    def get_text(self, locator):
        return self.find_visible(locator).text

    def wait_for_url(self, url_fragment):
        return self.wait.until(EC.url_contains(url_fragment))
