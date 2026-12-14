import json
import tempfile
import time
from pathlib import Path

from selenium import webdriver
from selenium.common.exceptions import TimeoutException, WebDriverException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

BASE = "https://www.saucedemo.com/"
PASSWORD = "secret_sauce"
OUT = Path("screenshots/defects")
OUT.mkdir(parents=True, exist_ok=True)
WAIT = 15

PRODUCTS = [
    "Sauce Labs Backpack",
    "Sauce Labs Bike Light",
    "Sauce Labs Bolt T-Shirt",
    "Sauce Labs Fleece Jacket",
    "Sauce Labs Onesie",
    "Test.allTheThings() T-Shirt (Red)",
]


def product_card_xpath(name):
    return (
        "//div[@class='inventory_item']"
        f"[.//div[contains(@class,'inventory_item_name') and normalize-space(text())='{name}']]"
    )


def make_driver():
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--no-first-run")
    options.add_argument("--user-data-dir=" + tempfile.mkdtemp(prefix="defect_chrome_"))
    return webdriver.Chrome(options=options)


def login(driver, username, wait=WAIT):
    driver.get(BASE)
    WebDriverWait(driver, wait).until(
        EC.visibility_of_element_located((By.ID, "user-name"))
    ).send_keys(username)
    driver.find_element(By.ID, "password").send_keys(PASSWORD)
    driver.find_element(By.CSS_SELECTOR, "[data-test='login-button']").click()
    WebDriverWait(driver, wait).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list"))
    )


def error_texts(driver):
    return [
        e.text.strip()
        for e in driver.find_elements(By.CSS_SELECTOR, "[data-test='error']")
    ]


def inventory_state(driver):
    images = []
    for img in driver.find_elements(By.CSS_SELECTOR, ".inventory_item_img img"):
        src = img.get_attribute("src")
        loaded = driver.execute_script("return arguments[0].naturalWidth > 0;", img)
        images.append({"src": src.split("/")[-1], "loaded": loaded})
    names = [
        e.text for e in driver.find_elements(By.CLASS_NAME, "inventory_item_name")
    ]
    return {
        "names": names,
        "images": images,
        "unique_image_srcs": len({i["src"] for i in images}),
        "broken_image_count": sum(1 for i in images if not i["loaded"]),
    }


def try_add_all(driver):
    results = []
    for name in PRODUCTS:
        locator = (By.XPATH, product_card_xpath(name) + "//button")
        try:
            button = driver.find_element(*locator)
            button.click()
            try:
                WebDriverWait(driver, 2).until(
                    EC.text_to_be_present_in_element(locator, "Remove")
                )
                results.append({"name": name, "button_text": "Remove"})
            except TimeoutException:
                results.append({"name": name, "button_text": button.text.strip()})
        except WebDriverException as exc:
            results.append({"name": name, "error": exc.__class__.__name__})
    badges = driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")
    return {"add_results": results, "badge": badges[0].text if badges else "0"}


def sort_check(driver):
    default = [
        e.text for e in driver.find_elements(By.CLASS_NAME, "inventory_item_name")
    ]
    Select(driver.find_element(By.CLASS_NAME, "product_sort_container")).select_by_value(
        "lohi"
    )
    try:
        WebDriverWait(driver, 2).until(
            lambda d: [
                e.text
                for e in d.find_elements(By.CLASS_NAME, "inventory_item_name")
            ]
            != default
        )
    except TimeoutException:
        pass
    after = [e.text for e in driver.find_elements(By.CLASS_NAME, "inventory_item_name")]
    return {"default": default, "after_lohi": after, "sort_changed": default != after}


def layout_metrics(driver):
    def rect(element):
        value = element.rect
        return {
            "x": round(value["x"], 1),
            "y": round(value["y"], 1),
            "w": round(value["width"], 1),
            "h": round(value["height"], 1),
        }

    badge = driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")
    return {
        "cart_link": rect(driver.find_element(By.CLASS_NAME, "shopping_cart_link")),
        "badge": rect(badge[0]) if badge else None,
        "menu": rect(driver.find_element(By.ID, "react-burger-menu-btn")),
        "sort": rect(driver.find_element(By.CLASS_NAME, "product_sort_container")),
        "image": driver.execute_script(
            "const i=document.querySelector('.inventory_item_img img');"
            "const r=i.getBoundingClientRect();"
            "return {x:r.x,y:r.y,w:r.width,h:r.height,nw:i.naturalWidth,nh:i.naturalHeight};"
        ),
    }


def checkout_and_finish(driver, username):
    driver.get(BASE + "cart.html")
    WebDriverWait(driver, WAIT).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "cart_list"))
    )
    items_before = len(driver.find_elements(By.CSS_SELECTOR, ".cart_list .cart_item"))
    remove_result = "no items"
    if items_before:
        driver.find_elements(By.CSS_SELECTOR, ".cart_list .cart_item button")[0].click()
        try:
            WebDriverWait(driver, 2).until(
                lambda d: len(d.find_elements(By.CSS_SELECTOR, ".cart_list .cart_item"))
                == items_before - 1
            )
            remove_result = "removed"
        except TimeoutException:
            remove_result = "not removed"
    items_after = len(driver.find_elements(By.CSS_SELECTOR, ".cart_list .cart_item"))

    result = {
        "items_before": items_before,
        "remove_result": remove_result,
        "items_after": items_after,
    }

    if items_after == 0:
        result["checkout"] = "skipped - empty cart"
        return result

    driver.find_element(By.ID, "checkout").click()
    try:
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located((By.ID, "first-name"))
        )
    except TimeoutException:
        result["checkout"] = "did not reach checkout step one"
        result["url_after_checkout_click"] = driver.current_url
        result["errors_after_checkout_click"] = error_texts(driver)
        driver.save_screenshot(str(OUT / f"{username}_checkout_blocked.png"))
        return result

    driver.find_element(By.ID, "first-name").send_keys("Juan")
    last_name_field = driver.find_element(By.ID, "last-name")
    result["last_name_prefilled_on_load"] = last_name_field.get_attribute("value")
    last_name_field.clear()
    last_name_field.send_keys("Dela Cruz")
    driver.find_element(By.ID, "postal-code").send_keys("1000")
    driver.find_element(By.ID, "continue").click()

    try:
        WebDriverWait(driver, WAIT).until(
            EC.visibility_of_element_located((By.ID, "finish"))
        )
    except TimeoutException:
        result["overview"] = "did not load"
        result["url_after_continue"] = driver.current_url
        result["errors_after_continue"] = error_texts(driver)
        driver.save_screenshot(str(OUT / f"{username}_overview_blocked.png"))
        return result

    driver.save_screenshot(str(OUT / f"{username}_overview.png"))
    driver.find_element(By.ID, "finish").click()
    time.sleep(1.5)
    result["url_after_finish"] = driver.current_url
    result["errors_after_finish"] = error_texts(driver)
    completed = driver.find_elements(By.CLASS_NAME, "complete-header")
    result["confirmation_header"] = completed[0].text if completed else None
    driver.save_screenshot(str(OUT / f"{username}_finish_result.png"))
    return result


def user_problem():
    driver = make_driver()
    try:
        login(driver, "problem_user")
        state = inventory_state(driver)
        sort = sort_check(driver)
        add = try_add_all(driver)
        driver.save_screenshot(str(OUT / "problem_user_inventory.png"))
        return {**state, "sort": sort, "cart": add}
    finally:
        driver.quit()


def user_error():
    driver = make_driver()
    try:
        login(driver, "error_user")
        add = try_add_all(driver)
        driver.save_screenshot(str(OUT / "error_user_inventory.png"))
        checkout = checkout_and_finish(driver, "error_user")
        return {"cart": add, "checkout": checkout}
    finally:
        driver.quit()


def user_visual():
    driver = make_driver()
    try:
        login(driver, "visual_user")
        driver.find_element(
            By.XPATH, product_card_xpath("Sauce Labs Backpack") + "//button"
        ).click()
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))
        )
        metrics = {"layout": layout_metrics(driver)}
        driver.save_screenshot(str(OUT / "visual_user_inventory.png"))
        return metrics
    finally:
        driver.quit()


def user_performance():
    driver = make_driver()
    try:
        start = time.monotonic()
        login(driver, "performance_glitch_user", wait=60)
        login_seconds = time.monotonic() - start
        driver.save_screenshot(str(OUT / "performance_glitch_user_inventory.png"))
        return {"login_seconds": round(login_seconds, 2)}
    finally:
        driver.quit()


def user_standard():
    driver = make_driver()
    try:
        start = time.monotonic()
        login(driver, "standard_user")
        login_seconds = time.monotonic() - start
        state = inventory_state(driver)
        driver.find_element(
            By.XPATH, product_card_xpath("Sauce Labs Backpack") + "//button"
        ).click()
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))
        )
        metrics = {"layout": layout_metrics(driver)}
        driver.save_screenshot(str(OUT / "standard_user_inventory.png"))
        return {"login_seconds": round(login_seconds, 2), **state, **metrics}
    finally:
        driver.quit()


def run():
    summary = {}
    for name, function in [
        ("standard_user", user_standard),
        ("problem_user", user_problem),
        ("error_user", user_error),
        ("visual_user", user_visual),
        ("performance_glitch_user", user_performance),
    ]:
        try:
            summary[name] = function()
        except Exception as exc:
            summary[name] = {"exploration_error": f"{exc.__class__.__name__}: {exc}"}
        print(f"--- {name} ---")
        print(json.dumps(summary[name], indent=2))

    path = Path("reports/defect_exploration.json")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"Saved exploration data to {path}")


if __name__ == "__main__":
    run()
