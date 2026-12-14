import pytest

from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from pages.overview_page import OverviewPage

pytestmark = pytest.mark.regression

PASSWORD = "secret_sauce"
PRODUCTS = ["Sauce Labs Backpack", "Sauce Labs Bike Light", "Sauce Labs Onesie"]
EXPECTED_TOTAL = 51.81


def test_full_purchase_flow(driver):
    login_page = LoginPage(driver).open()
    login_page.login("standard_user", PASSWORD)
    login_page.wait_for_successful_login()

    inventory_page = InventoryPage(driver).wait_for_load()
    for name in PRODUCTS:
        inventory_page.add_product_to_cart(name)
    inventory_page.wait_for_cart_badge_count(len(PRODUCTS))

    cart_page = inventory_page.open_cart()
    cart_page.wait_for_item_count(len(PRODUCTS))
    assert set(cart_page.get_product_names()) == set(PRODUCTS)
    cart_page.click_checkout()

    checkout_page = CheckoutPage(driver).wait_for_load()
    checkout_page.fill_customer_info("Juan", "Dela Cruz", "1000")
    checkout_page.click_continue()

    overview_page = OverviewPage(driver).wait_for_load()
    assert set(overview_page.get_product_names()) == set(PRODUCTS)
    assert overview_page.get_total() == pytest.approx(EXPECTED_TOTAL, abs=0.01)
    overview_page.click_finish()
    overview_page.wait_for_order_complete()
    assert overview_page.get_complete_header() == "Thank you for your order!"

    inventory_page = overview_page.back_home()
    assert "inventory.html" in inventory_page.driver.current_url
    assert not inventory_page.is_cart_badge_displayed()


def test_login_logout_login_flow(driver):
    login_page = LoginPage(driver).open()
    login_page.login("standard_user", PASSWORD)
    login_page.wait_for_successful_login()

    inventory_page = InventoryPage(driver).wait_for_load()
    login_page = inventory_page.logout()
    assert login_page.find_visible(login_page.USERNAME_INPUT).is_displayed()

    login_page.login("standard_user", PASSWORD)
    login_page.wait_for_successful_login()
    inventory_page = InventoryPage(driver).wait_for_load()

    assert "inventory.html" in inventory_page.driver.current_url
    assert inventory_page.count_products() == 6
    assert not inventory_page.is_cart_badge_displayed()
