import json
import tempfile

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE = "https://www.saucedemo.com/"
PASSWORD = "secret_sauce"


def read_prices(driver):
    return {
        item.find_element(By.CLASS_NAME, "inventory_item_name").text: item.find_element(
            By.CLASS_NAME, "inventory_item_price"
        ).text
        for item in driver.find_elements(By.CSS_SELECTOR, ".inventory_item")
    }


options = Options()
options.add_argument("--headless=new")
options.add_argument("--window-size=1920,1080")
options.add_argument("--user-data-dir=" + tempfile.mkdtemp(prefix="v2_"))
driver = webdriver.Chrome(options=options)
try:
    driver.get(BASE)
    WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located((By.ID, "user-name"))
    ).send_keys("visual_user")
    driver.find_element(By.ID, "password").send_keys(PASSWORD)
    driver.find_element(By.CSS_SELECTOR, "[data-test='login-button']").click()
    WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list"))
    )
    loads = []
    for _ in range(3):
        loads.append(read_prices(driver))
        driver.refresh()
        WebDriverWait(driver, 20).until(
            EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list"))
        )
    print(json.dumps(loads, indent=2))
    print("prices identical across 3 loads:", loads[0] == loads[1] == loads[2])
finally:
    driver.quit()
