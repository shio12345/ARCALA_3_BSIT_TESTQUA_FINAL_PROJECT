import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.config import Config


@pytest.mark.smoke
def test_saucedemo_homepage_loads(driver):
    driver.get(Config.BASE_URL)

    username_field = WebDriverWait(driver, Config.EXPLICIT_WAIT).until(
        EC.visibility_of_element_located((By.ID, "user-name"))
    )

    assert username_field.is_displayed()
    assert "Swag Labs" in driver.title
    assert driver.current_url.rstrip("/") == Config.BASE_URL.rstrip("/")
