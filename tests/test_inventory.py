import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

pytestmark = pytest.mark.inventory

PASSWORD = "secret_sauce"

EXPECTED_PRODUCTS = {
    "Sauce Labs Backpack": {
        "price": 29.99,
        "description": (
            "carry.allTheThings() with the sleek, streamlined Sly Pack that melds "
            "uncompromising style with unequaled laptop and tablet protection."
        ),
    },
    "Sauce Labs Bike Light": {
        "price": 9.99,
        "description": (
            "A red light isn't the desired state in testing but it sure helps when "
            "riding your bike at night. Water-resistant with 3 lighting modes, "
            "1 AAA battery included."
        ),
    },
    "Sauce Labs Bolt T-Shirt": {
        "price": 15.99,
        "description": (
            "Get your testing superhero on with the Sauce Labs bolt T-shirt. From "
            "American Apparel, 100% ringspun combed cotton, heather gray with red bolt."
        ),
    },
    "Sauce Labs Fleece Jacket": {
        "price": 49.99,
        "description": (
            "It's not every day that you come across a midweight quarter-zip fleece "
            "jacket capable of handling everything from a relaxing day outdoors to a "
            "busy day at the office."
        ),
    },
    "Sauce Labs Onesie": {
        "price": 7.99,
        "description": (
            "Rib snap infant onesie for the junior automation engineer in development. "
            "Reinforced 3-snap bottom closure, two-needle hemmed sleeved and bottom "
            "won't unravel."
        ),
    },
    "Test.allTheThings() T-Shirt (Red)": {
        "price": 15.99,
        "description": (
            "This classic Sauce Labs t-shirt is perfect to wear when cozying up to your "
            "keyboard to automate a few tests. Super-soft and comfy ringspun combed cotton."
        ),
    },
}

NAME_ASC = list(EXPECTED_PRODUCTS)
NAME_DESC = list(reversed(NAME_ASC))
PRICE_ASC = [
    "Sauce Labs Onesie",
    "Sauce Labs Bike Light",
    "Sauce Labs Bolt T-Shirt",
    "Test.allTheThings() T-Shirt (Red)",
    "Sauce Labs Backpack",
    "Sauce Labs Fleece Jacket",
]
PRICE_DESC = [
    "Sauce Labs Fleece Jacket",
    "Sauce Labs Backpack",
    "Sauce Labs Bolt T-Shirt",
    "Test.allTheThings() T-Shirt (Red)",
    "Sauce Labs Bike Light",
    "Sauce Labs Onesie",
]


@pytest.fixture()
def inventory_page(driver):
    login_page = LoginPage(driver).open()
    login_page.login("standard_user", PASSWORD)
    login_page.wait_for_successful_login()
    return InventoryPage(driver).wait_for_load()


def test_inventory_page_loads(inventory_page):
    assert "inventory.html" in inventory_page.driver.current_url
    assert inventory_page.get_text(inventory_page.PAGE_TITLE) == "Products"
    assert inventory_page.find_visible(inventory_page.INVENTORY_LIST).is_displayed()
    assert inventory_page.count_products() == len(EXPECTED_PRODUCTS)


def test_product_names_are_displayed(inventory_page):
    assert inventory_page.get_product_names() == NAME_ASC


def test_product_prices_are_displayed(inventory_page):
    actual_prices = {
        product["name"]: product["price"]
        for product in inventory_page.get_product_data()
    }
    expected_prices = {
        name: product["price"] for name, product in EXPECTED_PRODUCTS.items()
    }
    assert actual_prices == expected_prices


def test_product_descriptions_are_displayed(inventory_page):
    actual_descriptions = {
        product["name"]: product["description"]
        for product in inventory_page.get_product_data()
    }
    expected_descriptions = {
        name: product["description"] for name, product in EXPECTED_PRODUCTS.items()
    }
    assert actual_descriptions == expected_descriptions


@pytest.mark.parametrize(
    "sort_value, expected_names",
    [
        pytest.param("az", NAME_ASC, id="name-a-to-z"),
        pytest.param("za", NAME_DESC, id="name-z-to-a"),
    ],
)
def test_sort_products_by_name(inventory_page, sort_value, expected_names):
    inventory_page.sort_by(sort_value)
    assert inventory_page.get_product_names() == expected_names


@pytest.mark.parametrize(
    "sort_value, expected_names",
    [
        pytest.param("lohi", PRICE_ASC, id="price-low-to-high"),
        pytest.param("hilo", PRICE_DESC, id="price-high-to-low"),
    ],
)
def test_sort_products_by_price(inventory_page, sort_value, expected_names):
    inventory_page.sort_by(sort_value)

    assert inventory_page.get_product_names() == expected_names
    prices = inventory_page.get_product_prices()
    assert prices == sorted(prices, reverse=(sort_value == "hilo"))


def test_cart_badge_is_hidden_when_cart_is_empty(inventory_page):
    assert not inventory_page.is_cart_badge_displayed()
    assert inventory_page.get_cart_badge_count() == 0


def test_add_single_product_to_cart(inventory_page):
    inventory_page.add_product_to_cart("Sauce Labs Backpack")
    inventory_page.wait_for_cart_badge_count(1)

    assert inventory_page.get_cart_badge_count() == 1
    assert inventory_page.get_product_button_text("Sauce Labs Backpack") == "Remove"


def test_add_multiple_products_to_cart(inventory_page):
    products = ["Sauce Labs Backpack", "Sauce Labs Bike Light", "Sauce Labs Onesie"]

    for name in products:
        inventory_page.add_product_to_cart(name)

    inventory_page.wait_for_cart_badge_count(len(products))
    assert inventory_page.get_cart_badge_count() == len(products)
    for name in products:
        assert inventory_page.get_product_button_text(name) == "Remove"


def test_remove_product_from_inventory(inventory_page):
    inventory_page.add_product_to_cart("Sauce Labs Backpack")
    inventory_page.add_product_to_cart("Sauce Labs Bike Light")
    inventory_page.wait_for_cart_badge_count(2)

    inventory_page.remove_product_from_cart("Sauce Labs Backpack")
    inventory_page.wait_for_cart_badge_count(1)

    assert inventory_page.get_cart_badge_count() == 1
    assert inventory_page.get_product_button_text("Sauce Labs Backpack") == "Add to cart"
    assert inventory_page.get_product_button_text("Sauce Labs Bike Light") == "Remove"


@pytest.mark.ui
def test_inventory_ui_elements(inventory_page):
    assert inventory_page.get_page_title() == "Products"
    assert inventory_page.get_sort_options() == [
        "Name (A to Z)",
        "Name (Z to A)",
        "Price (low to high)",
        "Price (high to low)",
    ]
    assert inventory_page.find_visible(inventory_page.CART_LINK).is_displayed()
    assert inventory_page.find_visible(inventory_page.MENU_BUTTON).is_displayed()


@pytest.mark.data
def test_product_data_integrity(inventory_page):
    products = inventory_page.get_product_data()
    names = [product["name"] for product in products]

    assert len(products) == 6
    assert len(set(names)) == 6
    assert all(product["price"] > 0 for product in products)
    assert all(product["description"] for product in products)


@pytest.mark.boundary
def test_add_all_products_to_cart(inventory_page):
    names = inventory_page.get_product_names()
    for name in names:
        inventory_page.add_product_to_cart(name)

    inventory_page.wait_for_cart_badge_count(len(names))

    assert inventory_page.get_cart_badge_count() == 6
    for name in names:
        assert inventory_page.get_product_button_text(name) == "Remove"
