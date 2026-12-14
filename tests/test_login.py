import pytest

from pages.login_page import LoginPage

pytestmark = pytest.mark.login

PASSWORD = "secret_sauce"
VALID_USERNAMES = [
    "standard_user",
    "problem_user",
    "performance_glitch_user",
    "error_user",
    "visual_user",
]
INVALID_CREDENTIALS_ERROR = (
    "Epic sadface: Username and password do not match any user in this service"
)
USERNAME_REQUIRED_ERROR = "Epic sadface: Username is required"
PASSWORD_REQUIRED_ERROR = "Epic sadface: Password is required"
LOCKED_OUT_ERROR = "Epic sadface: Sorry, this user has been locked out."


@pytest.fixture()
def login_page(driver):
    return LoginPage(driver).open()


@pytest.mark.parametrize("username", VALID_USERNAMES)
def test_login_with_valid_credentials(login_page, username):
    login_page.login(username, PASSWORD)
    assert login_page.wait_for_successful_login()


@pytest.mark.parametrize("username", ["invalid_user", "standard_user_1"])
def test_login_with_invalid_username(login_page, username):
    login_page.login(username, PASSWORD)
    assert login_page.get_error_message() == INVALID_CREDENTIALS_ERROR


@pytest.mark.parametrize("password", ["wrong_password", "secret_sauce1"])
def test_login_with_invalid_password(login_page, password):
    login_page.login("standard_user", password)
    assert login_page.get_error_message() == INVALID_CREDENTIALS_ERROR


@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        pytest.param("", "", USERNAME_REQUIRED_ERROR, id="both-empty"),
        pytest.param("", PASSWORD, USERNAME_REQUIRED_ERROR, id="empty-username"),
        pytest.param("standard_user", "", PASSWORD_REQUIRED_ERROR, id="empty-password"),
    ],
)
def test_login_with_empty_credentials(login_page, username, password, expected_error):
    login_page.login(username, password)
    assert login_page.get_error_message() == expected_error


def test_login_with_locked_out_user(login_page):
    login_page.login("locked_out_user", PASSWORD)
    assert login_page.get_error_message() == LOCKED_OUT_ERROR


@pytest.mark.ui
def test_login_page_ui_elements(login_page):
    assert login_page.get_logo_text() == "Swag Labs"
    assert login_page.get_login_button_text() == "Login"
    assert login_page.get_username_placeholder() == "Username"
    assert login_page.get_password_placeholder() == "Password"
    assert login_page.get_password_input_type() == "password"


@pytest.mark.boundary
def test_login_with_whitespace_only_username(login_page):
    login_page.login("   ", PASSWORD)
    assert login_page.get_error_message() == INVALID_CREDENTIALS_ERROR


@pytest.mark.boundary
def test_login_with_very_long_credentials(login_page):
    login_page.login("a" * 200, "b" * 200)
    assert login_page.get_error_message() == INVALID_CREDENTIALS_ERROR
