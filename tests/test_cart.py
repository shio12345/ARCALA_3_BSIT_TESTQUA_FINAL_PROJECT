import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

pytestmark = pytest.mark.cart

PASSWORD = "secret_sauce"
BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"
ONESIE = "Sauce Labs Onesie"


@pytest.fixture()
def inventory_page(driver):
    login_page = LoginPage(driver).open()
    login_page.login("standard_user", PASSWORD)
    login_page.wait_for_successful_login()
    return InventoryPage(driver).wait_for_load()


def test_open_empty_shopping_cart(inventory_page):
    cart_page = inventory_page.open_cart()

    assert "cart.html" in cart_page.driver.current_url
    assert cart_page.get_cart_item_count() == 0
    assert cart_page.get_cart_badge_count() == 0


def test_selected_products_are_shown_in_cart(inventory_page):
    selected_products = {BACKPACK: 29.99, ONESIE: 7.99}

    for name in selected_products:
        inventory_page.add_product_to_cart(name)
    inventory_page.wait_for_cart_badge_count(len(selected_products))

    cart_page = inventory_page.open_cart()
    actual_products = {
        product["name"]: product for product in cart_page.get_product_data()
    }

    assert set(actual_products) == set(selected_products)
    for name, price in selected_products.items():
        assert actual_products[name]["price"] == price
        assert actual_products[name]["quantity"] == 1
    assert cart_page.get_cart_badge_count() == len(selected_products)


def test_remove_product_from_cart(inventory_page):
    for name in (BACKPACK, BIKE_LIGHT):
        inventory_page.add_product_to_cart(name)
    inventory_page.wait_for_cart_badge_count(2)

    cart_page = inventory_page.open_cart()
    cart_page.wait_for_item_count(2)

    cart_page.remove_product(BACKPACK)
    cart_page.wait_for_item_count(1)

    assert cart_page.get_product_names() == [BIKE_LIGHT]
    assert cart_page.get_cart_badge_count() == 1


def test_remove_all_products_from_cart(inventory_page):
    for name in (BACKPACK, ONESIE):
        inventory_page.add_product_to_cart(name)
    inventory_page.wait_for_cart_badge_count(2)

    cart_page = inventory_page.open_cart()
    cart_page.wait_for_item_count(2)

    for name in (BACKPACK, ONESIE):
        cart_page.remove_product(name)
    cart_page.wait_for_item_count(0)

    assert cart_page.get_cart_item_count() == 0
    assert cart_page.get_cart_badge_count() == 0


def test_continue_shopping_returns_to_inventory(inventory_page):
    inventory_page.add_product_to_cart(BACKPACK)
    inventory_page.wait_for_cart_badge_count(1)

    cart_page = inventory_page.open_cart()
    cart_page.wait_for_item_count(1)

    inventory = cart_page.continue_shopping()

    assert "inventory.html" in inventory.driver.current_url
    assert inventory.count_products() == 6
    assert inventory.get_cart_badge_count() == 1


def test_proceed_to_checkout(inventory_page):
    inventory_page.add_product_to_cart(BACKPACK)
    inventory_page.wait_for_cart_badge_count(1)

    cart_page = inventory_page.open_cart()
    cart_page.wait_for_item_count(1)

    cart_page.click_checkout()

    assert cart_page.wait_for_checkout()
    assert "checkout-step-one.html" in cart_page.driver.current_url


@pytest.mark.ui
def test_cart_ui_elements(inventory_page):
    inventory_page.add_product_to_cart(BACKPACK)
    inventory_page.wait_for_cart_badge_count(1)

    cart_page = inventory_page.open_cart()
    cart_page.wait_for_item_count(1)

    assert cart_page.get_text(cart_page.CART_QUANTITY_LABEL).strip() == "QTY"
    assert cart_page.get_text(cart_page.CART_DESC_LABEL).strip() == "Description"
    assert cart_page.find_visible(cart_page.CONTINUE_SHOPPING_BUTTON).is_displayed()
    assert cart_page.find_visible(cart_page.CHECKOUT_BUTTON).is_displayed()


@pytest.mark.boundary
def test_badge_disappears_when_last_item_is_removed(inventory_page):
    inventory_page.add_product_to_cart(BACKPACK)
    inventory_page.wait_for_cart_badge_count(1)

    cart_page = inventory_page.open_cart()
    cart_page.wait_for_item_count(1)

    cart_page.remove_product(BACKPACK)
    cart_page.wait_for_item_count(0)

    assert cart_page.get_cart_item_count() == 0
    assert cart_page.get_cart_badge_count() == 0
