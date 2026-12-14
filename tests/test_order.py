import pytest

from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from pages.overview_page import OverviewPage

pytestmark = pytest.mark.order

PASSWORD = "secret_sauce"
BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"
ONESIE = "Sauce Labs Onesie"
SELECTED_PRODUCTS = {BACKPACK: 29.99, BIKE_LIGHT: 9.99, ONESIE: 7.99}
EXPECTED_SUBTOTAL = 47.97
TAX_RATE = 0.08

VALID_FIRST_NAME = "Juan"
VALID_LAST_NAME = "Dela Cruz"
VALID_POSTAL_CODE = "1000"


@pytest.fixture()
def overview_page(driver):
    login_page = LoginPage(driver).open()
    login_page.login("standard_user", PASSWORD)
    login_page.wait_for_successful_login()

    inventory_page = InventoryPage(driver).wait_for_load()
    for name in SELECTED_PRODUCTS:
        inventory_page.add_product_to_cart(name)
    inventory_page.wait_for_cart_badge_count(len(SELECTED_PRODUCTS))

    cart_page = inventory_page.open_cart()
    cart_page.wait_for_item_count(len(SELECTED_PRODUCTS))
    cart_page.click_checkout()

    checkout_page = CheckoutPage(driver).wait_for_load()
    checkout_page.fill_customer_info(
        VALID_FIRST_NAME, VALID_LAST_NAME, VALID_POSTAL_CODE
    )
    checkout_page.click_continue()

    return OverviewPage(driver).wait_for_load()


def test_overview_lists_selected_products(overview_page):
    actual_products = {
        product["name"]: product for product in overview_page.get_product_data()
    }

    assert set(actual_products) == set(SELECTED_PRODUCTS)
    for name, price in SELECTED_PRODUCTS.items():
        assert actual_products[name]["price"] == price
        assert actual_products[name]["quantity"] == 1


def test_item_subtotal_matches_product_prices(overview_page):
    assert overview_page.get_item_subtotal() == pytest.approx(
        EXPECTED_SUBTOTAL, abs=0.001
    )
    assert overview_page.get_item_subtotal() == pytest.approx(
        sum(SELECTED_PRODUCTS.values()), abs=0.001
    )


def test_tax_is_eight_percent_of_subtotal(overview_page):
    subtotal = overview_page.get_item_subtotal()
    tax = overview_page.get_tax()

    assert tax == pytest.approx(subtotal * TAX_RATE, abs=0.01)


def test_total_equals_subtotal_plus_tax(overview_page):
    subtotal = overview_page.get_item_subtotal()
    tax = overview_page.get_tax()
    total = overview_page.get_total()

    assert total == pytest.approx(subtotal + tax, abs=0.01)
    assert total == pytest.approx(
        EXPECTED_SUBTOTAL + EXPECTED_SUBTOTAL * TAX_RATE, abs=0.01
    )


def test_finish_order_shows_confirmation(overview_page):
    overview_page.click_finish()
    overview_page.wait_for_order_complete()

    assert "checkout-complete.html" in overview_page.driver.current_url
    assert overview_page.get_page_title() == "Checkout: Complete!"
    assert overview_page.get_complete_header() == "Thank you for your order!"


def test_order_confirmation_message(overview_page):
    overview_page.click_finish()
    overview_page.wait_for_order_complete()

    assert overview_page.get_complete_text() == (
        "Your order has been dispatched, and will arrive just as fast as the "
        "pony can get there!"
    )


def test_back_home_returns_to_inventory(overview_page):
    overview_page.click_finish()
    overview_page.wait_for_order_complete()

    inventory_page = overview_page.back_home()

    assert "inventory.html" in inventory_page.driver.current_url
    assert inventory_page.count_products() == 6
    assert not inventory_page.is_cart_badge_displayed()
    assert inventory_page.get_cart_badge_count() == 0
