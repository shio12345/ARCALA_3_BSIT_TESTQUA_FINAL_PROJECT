import base64
import re
import shutil
import tempfile
from datetime import datetime
from pathlib import Path

import pytest
from pytest_html import extras
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.chrome.options import Options

from config.config import Config

SCREENSHOTS_DIR = Path("screenshots")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when != "call" or not report.failed:
        return

    browser = item.funcargs.get("driver")
    if browser is None:
        return

    SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
    safe_nodeid = re.sub(r"[^A-Za-z0-9_.-]+", "_", item.nodeid).strip("_")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    screenshot_path = SCREENSHOTS_DIR / f"{safe_nodeid}_{timestamp}.png"

    try:
        browser.save_screenshot(str(screenshot_path))
        encoded = base64.b64encode(screenshot_path.read_bytes()).decode("ascii")
    except (WebDriverException, OSError):
        return

    report.extras = getattr(report, "extras", [])
    report.extras.append(
        extras.png(encoded, name=f"Screenshot: {screenshot_path.name}")
    )

    try:
        report.extras.append(extras.text(browser.current_url, name="URL at failure"))
    except WebDriverException:
        pass


@pytest.fixture()
def driver():
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--no-first-run")
    options.add_argument("--no-default-browser-check")

    if Config.HEADLESS:
        options.add_argument("--headless=new")

    profile_dir = tempfile.mkdtemp(prefix="saucedemo_chrome_")
    options.add_argument(f"--user-data-dir={profile_dir}")

    browser = None
    try:
        browser = webdriver.Chrome(options=options)
        browser.set_page_load_timeout(Config.PAGE_LOAD_TIMEOUT)
        yield browser
    finally:
        if browser is not None:
            browser.quit()
        shutil.rmtree(profile_dir, ignore_errors=True)
