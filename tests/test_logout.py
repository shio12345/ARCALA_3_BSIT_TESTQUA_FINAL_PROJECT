import pytest

from config.config import Config
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

pytestmark = pytest.mark.logout

PASSWORD = "secret_sauce"
SESSION_ERROR = (
    "Epic sadface: You can only access '/inventory.html' when you are logged in."
)


@pytest.fixture()
def inventory_page(driver):
    login_page = LoginPage(driver).open()
    login_page.login("standard_user", PASSWORD)
    login_page.wait_for_successful_login()
    return InventoryPage(driver).wait_for_load()


def test_logout_returns_to_login_page(inventory_page):
    login_page = inventory_page.logout()

    assert login_page.find_visible(login_page.USERNAME_INPUT).is_displayed()
    assert "saucedemo.com" in login_page.driver.current_url
    assert "inventory.html" not in login_page.driver.current_url


def test_menu_shows_expected_links(inventory_page):
    inventory_page.open_menu()

    assert inventory_page.find_visible(inventory_page.ALL_ITEMS_LINK).is_displayed()
    assert inventory_page.find_visible(
        inventory_page.RESET_APP_STATE_LINK
    ).is_displayed()
    assert inventory_page.find_visible(inventory_page.LOGOUT_LINK).is_displayed()


def test_logged_out_user_cannot_access_inventory(inventory_page):
    login_page = inventory_page.logout()

    login_page.driver.get(f"{Config.BASE_URL}inventory.html")

    assert login_page.get_error_message() == SESSION_ERROR


def test_login_again_after_logout(inventory_page):
    login_page = inventory_page.logout()

    login_page.login("standard_user", PASSWORD)
    login_page.wait_for_successful_login()

    inventory_page = InventoryPage(inventory_page.driver).wait_for_load()

    assert "inventory.html" in inventory_page.driver.current_url
    assert inventory_page.count_products() == 6
