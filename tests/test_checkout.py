import pytest

from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from pages.overview_page import OverviewPage

pytestmark = pytest.mark.checkout

PASSWORD = "secret_sauce"
BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"
SELECTED_PRODUCTS = {BACKPACK: 29.99, BIKE_LIGHT: 9.99}

VALID_FIRST_NAME = "Juan"
VALID_LAST_NAME = "Dela Cruz"
VALID_POSTAL_CODE = "1000"

FIRST_NAME_REQUIRED_ERROR = "Error: First Name is required"
LAST_NAME_REQUIRED_ERROR = "Error: Last Name is required"
POSTAL_CODE_REQUIRED_ERROR = "Error: Postal Code is required"


@pytest.fixture()
def checkout_page(driver):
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

    return CheckoutPage(driver).wait_for_load()


def test_checkout_page_loads(checkout_page):
    assert "checkout-step-one.html" in checkout_page.driver.current_url
    assert checkout_page.get_page_title() == "Checkout: Your Information"
    assert checkout_page.find_visible(checkout_page.FIRST_NAME_INPUT).is_displayed()
    assert checkout_page.find_visible(checkout_page.LAST_NAME_INPUT).is_displayed()
    assert checkout_page.find_visible(checkout_page.POSTAL_CODE_INPUT).is_displayed()


def test_valid_customer_information_continues_to_overview(checkout_page):
    checkout_page.fill_customer_info(
        VALID_FIRST_NAME, VALID_LAST_NAME, VALID_POSTAL_CODE
    )
    checkout_page.click_continue()

    overview_page = OverviewPage(checkout_page.driver).wait_for_load()

    assert "checkout-step-two.html" in overview_page.driver.current_url
    assert overview_page.get_page_title() == "Checkout: Overview"


@pytest.mark.parametrize(
    "first_name, last_name, postal_code, expected_error",
    [
        pytest.param(
            "", VALID_LAST_NAME, VALID_POSTAL_CODE,
            FIRST_NAME_REQUIRED_ERROR, id="empty-first-name",
        ),
        pytest.param(
            VALID_FIRST_NAME, "", VALID_POSTAL_CODE,
            LAST_NAME_REQUIRED_ERROR, id="empty-last-name",
        ),
        pytest.param(
            VALID_FIRST_NAME, VALID_LAST_NAME, "",
            POSTAL_CODE_REQUIRED_ERROR, id="empty-postal-code",
        ),
        pytest.param(
            "", "", "", FIRST_NAME_REQUIRED_ERROR, id="all-fields-empty",
        ),
    ],
)
def test_checkout_requires_customer_information(
    checkout_page, first_name, last_name, postal_code, expected_error
):
    checkout_page.fill_customer_info(first_name, last_name, postal_code)
    checkout_page.click_continue()

    assert checkout_page.get_error_message() == expected_error
    assert "checkout-step-one.html" in checkout_page.driver.current_url


def test_cancel_returns_to_cart(checkout_page):
    cart_page = checkout_page.cancel_checkout()

    assert "cart.html" in cart_page.driver.current_url
    assert cart_page.get_cart_item_count() == len(SELECTED_PRODUCTS)


def test_checkout_overview_shows_selected_products(checkout_page):
    checkout_page.fill_customer_info(
        VALID_FIRST_NAME, VALID_LAST_NAME, VALID_POSTAL_CODE
    )
    checkout_page.click_continue()

    overview_page = OverviewPage(checkout_page.driver).wait_for_load()
    actual_products = {
        product["name"]: product for product in overview_page.get_product_data()
    }

    assert set(actual_products) == set(SELECTED_PRODUCTS)
    for name, price in SELECTED_PRODUCTS.items():
        assert actual_products[name]["price"] == price
        assert actual_products[name]["quantity"] == 1


def test_overview_cancel_returns_to_inventory(checkout_page):
    checkout_page.fill_customer_info(
        VALID_FIRST_NAME, VALID_LAST_NAME, VALID_POSTAL_CODE
    )
    checkout_page.click_continue()

    overview_page = OverviewPage(checkout_page.driver).wait_for_load()
    inventory_page = overview_page.cancel_checkout()

    assert "inventory.html" in inventory_page.driver.current_url
    assert inventory_page.count_products() == 6


@pytest.mark.data
def test_checkout_accepts_alphanumeric_postal_code(checkout_page):
    checkout_page.fill_customer_info(VALID_FIRST_NAME, VALID_LAST_NAME, "ABCDE")
    checkout_page.click_continue()

    overview_page = OverviewPage(checkout_page.driver).wait_for_load()

    assert "checkout-step-two.html" in overview_page.driver.current_url
