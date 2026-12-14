# Test Case Documentation - SauceDemo Automation Testing

## Document information

| Field | Value |
|---|---|
| Project | SauceDemo Automation Testing |
| Application under test | https://www.saucedemo.com/ |
| Programming language | Python 3.15.2 |
| Automation tool | Selenium WebDriver 4.54.0 |
| Testing framework | pytest 9.2.0 with pytest-html 4.2.0 |
| Design pattern | Page Object Model (POM) |
| Browser | Google Chrome 158.0.8127.108 |
| Operating system | Windows 11 |
| Final execution date | 15 December 2026 |
| Evidence | `reports/test_report.html` (63 passed, 0 failed, 0 skipped, 4:55) |
| Author | Shyriel Arcala |

## Purpose and scope

This document describes the 63 automated test cases implemented in the project. Every test case maps to an existing pytest test in the `tests/` directory and was executed in the final full run documented in `reports/test_report.html`.

The suite covers eight modules: login and authentication, product inventory, product sorting, shopping cart, checkout information, order overview and completion, logout and session management, and end-to-end regression.

The intentionally impaired SauceDemo accounts (`problem_user`, `error_user`, `visual_user`) are used only for login verification inside the automated pass/fail suite. Their defective inventory, cart, and checkout behavior is documented separately in `reports/defect_report.md` (DEF-001 to DEF-009) and is not mixed into the regression results.

## Test environment

| Component | Value |
|---|---|
| Browser | Google Chrome 158.0.8127.108 |
| ChromeDriver | Resolved automatically by Selenium Manager |
| Python | 3.15.2 in `.venv` |
| Selenium WebDriver | 4.54.0 |
| pytest | 9.2.0 |
| pytest-html | 4.2.0 |
| Operating system | Windows 11 |
| Network | Public internet access required |

## Execution evidence and status rules

- The final automated execution is recorded in `reports/test_report.html`: **63 tests passed, 0 failed, 0 skipped, 0 errors, duration 00:04:55**, generated on 15 December 2026.
- A status of **Pass** is used only because each corresponding test appears as passed in that committed report. Statuses are not assumed.
- A status of **Fail** would mean verified execution showed a mismatch with the expected result.
- A status of **Not Executed** is used when no verified execution evidence exists. No test case in this document uses that status.
- Actual results below describe the observed behavior supported by the passing automated assertions. No manual retesting was performed for this document.
- Parametrized tests are documented as separate test cases because each input is a separate automated execution with its own result.

## Test accounts

| Account | Password | Use in this suite | Notes |
|---|---|---|---|
| `standard_user` | `secret_sauce` | Main functional flows, cart, checkout, order, logout, regression | Deterministic account used for pass/fail assertions |
| `problem_user` | `secret_sauce` | Valid login test only | Intentional defects documented as DEF-001 to DEF-003 |
| `error_user` | `secret_sauce` | Valid login test only | Intentional defects documented as DEF-004 to DEF-006 |
| `performance_glitch_user` | `secret_sauce` | Valid login test only | Intentionally slow login; slowness is not treated as a defect |
| `visual_user` | `secret_sauce` | Valid login test only | Intentional defects documented as DEF-007 to DEF-009 |
| `locked_out_user` | `secret_sauce` | Negative login test | Login is rejected with a locked-out error |

## Common test data

| Data | Value |
|---|---|
| Product: Sauce Labs Backpack | 29.99 |
| Product: Sauce Labs Bike Light | 9.99 |
| Product: Sauce Labs Bolt T-Shirt | 15.99 |
| Product: Sauce Labs Fleece Jacket | 49.99 |
| Product: Sauce Labs Onesie | 7.99 |
| Product: Test.allTheThings() T-Shirt (Red) | 15.99 |
| Checkout customer | Juan / Dela Cruz / 1000 |
| Alphanumeric postal code | ABCDE |
| Order selection | Backpack, Bike Light, Onesie |
| Expected subtotal | 47.97 |
| Expected tax (8%) | 3.84 |
| Expected total | 51.81 |

## Module summary

| Module | Test cases | TC range |
|---|---|---|
| Module 1: Login and Authentication | 17 | TC-001 to TC-017 |
| Module 2: Product Inventory | 11 | TC-018 to TC-028 |
| Module 3: Product Sorting | 4 | TC-029 to TC-032 |
| Module 4: Shopping Cart | 8 | TC-033 to TC-040 |
| Module 5: Checkout Information | 10 | TC-041 to TC-050 |
| Module 6: Order Overview and Completion | 7 | TC-051 to TC-057 |
| Module 7: Logout and Session Management | 4 | TC-058 to TC-061 |
| Module 8: Regression and End-to-End Testing | 2 | TC-062 to TC-063 |
| **Total** | **63** | |

---

## Module 1: Login and Authentication (TC-001 to TC-017)

### TC-001 - Login page availability smoke check

| Field | Details |
|---|---|
| Test Case ID | TC-001 |
| Test Case Title | Login page loads and the login form is available |
| Module | Module 1: Login and Authentication |
| Test Objective | Verify that SauceDemo is reachable and that the login form is displayed |
| Preconditions | Common environment preconditions met: Chrome installed, dependencies installed, internet access, fresh browser session |
| Test Data | URL: `https://www.saucedemo.com/` |
| Test Steps | 1. Open the base URL.<br>2. Wait until the username field is visible.<br>3. Read the page title and current URL. |
| Expected Result | Username field is visible; page title contains "Swag Labs"; current URL equals the base URL |
| Actual Result | The login page loaded, the username field was visible, and the title and URL matched expectations; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_smoke.py::test_saucedemo_homepage_loads` |

### TC-002 - Login with valid credentials for standard_user

| Field | Details |
|---|---|
| Test Case ID | TC-002 |
| Test Case Title | Login with standard_user valid credentials |
| Module | Module 1: Login and Authentication |
| Test Objective | Verify that the standard account authenticates successfully |
| Preconditions | Common environment preconditions met; login page open |
| Test Data | Username: `standard_user`; Password: `secret_sauce` |
| Test Steps | 1. Enter the username.<br>2. Enter the password.<br>3. Click Login.<br>4. Wait for successful login. |
| Expected Result | User is redirected to the inventory page |
| Actual Result | Login succeeded and the inventory page was reached; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_login.py::test_login_with_valid_credentials[standard_user]` |

### TC-003 - Login with valid credentials for problem_user

| Field | Details |
|---|---|
| Test Case ID | TC-003 |
| Test Case Title | Login with problem_user valid credentials |
| Module | Module 1: Login and Authentication |
| Test Objective | Verify that problem_user can authenticate successfully |
| Preconditions | Common environment preconditions met; login page open |
| Test Data | Username: `problem_user`; Password: `secret_sauce` |
| Test Steps | 1. Enter the username.<br>2. Enter the password.<br>3. Click Login.<br>4. Wait for successful login. |
| Expected Result | User is redirected to the inventory page |
| Actual Result | Login succeeded and the inventory page was reached; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_login.py::test_login_with_valid_credentials[problem_user]` |

### TC-004 - Login with valid credentials for performance_glitch_user

| Field | Details |
|---|---|
| Test Case ID | TC-004 |
| Test Case Title | Login with performance_glitch_user valid credentials |
| Module | Module 1: Login and Authentication |
| Test Objective | Verify that performance_glitch_user authenticates successfully within the explicit wait limit |
| Preconditions | Common environment preconditions met; login page open |
| Test Data | Username: `performance_glitch_user`; Password: `secret_sauce` |
| Test Steps | 1. Enter the username.<br>2. Enter the password.<br>3. Click Login.<br>4. Wait for successful login. |
| Expected Result | User is redirected to the inventory page; the account is intentionally slow but still succeeds |
| Actual Result | Login succeeded after a slower response and the inventory page was reached; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_login.py::test_login_with_valid_credentials[performance_glitch_user]` |

### TC-005 - Login with valid credentials for error_user

| Field | Details |
|---|---|
| Test Case ID | TC-005 |
| Test Case Title | Login with error_user valid credentials |
| Module | Module 1: Login and Authentication |
| Test Objective | Verify that error_user can authenticate successfully |
| Preconditions | Common environment preconditions met; login page open |
| Test Data | Username: `error_user`; Password: `secret_sauce` |
| Test Steps | 1. Enter the username.<br>2. Enter the password.<br>3. Click Login.<br>4. Wait for successful login. |
| Expected Result | User is redirected to the inventory page |
| Actual Result | Login succeeded and the inventory page was reached; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_login.py::test_login_with_valid_credentials[error_user]` |

### TC-006 - Login with valid credentials for visual_user

| Field | Details |
|---|---|
| Test Case ID | TC-006 |
| Test Case Title | Login with visual_user valid credentials |
| Module | Module 1: Login and Authentication |
| Test Objective | Verify that visual_user can authenticate successfully |
| Preconditions | Common environment preconditions met; login page open |
| Test Data | Username: `visual_user`; Password: `secret_sauce` |
| Test Steps | 1. Enter the username.<br>2. Enter the password.<br>3. Click Login.<br>4. Wait for successful login. |
| Expected Result | User is redirected to the inventory page |
| Actual Result | Login succeeded and the inventory page was reached; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_login.py::test_login_with_valid_credentials[visual_user]` |

### TC-007 - Login with invalid username: invalid_user

| Field | Details |
|---|---|
| Test Case ID | TC-007 |
| Test Case Title | Login rejected for invalid username invalid_user |
| Module | Module 1: Login and Authentication |
| Test Objective | Verify that a non-existent username is rejected |
| Preconditions | Common environment preconditions met; login page open |
| Test Data | Username: `invalid_user`; Password: `secret_sauce` |
| Test Steps | 1. Enter the invalid username.<br>2. Enter the password.<br>3. Click Login.<br>4. Read the error message. |
| Expected Result | Error message: "Epic sadface: Username and password do not match any user in this service"; user stays on the login page |
| Actual Result | The exact invalid-credentials error was displayed; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_login.py::test_login_with_invalid_username[invalid_user]` |

### TC-008 - Login with invalid username: standard_user_1

| Field | Details |
|---|---|
| Test Case ID | TC-008 |
| Test Case Title | Login rejected for invalid username standard_user_1 |
| Module | Module 1: Login and Authentication |
| Test Objective | Verify that a username with a suffix is rejected |
| Preconditions | Common environment preconditions met; login page open |
| Test Data | Username: `standard_user_1`; Password: `secret_sauce` |
| Test Steps | 1. Enter the invalid username.<br>2. Enter the password.<br>3. Click Login.<br>4. Read the error message. |
| Expected Result | Error message: "Epic sadface: Username and password do not match any user in this service"; user stays on the login page |
| Actual Result | The exact invalid-credentials error was displayed; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_login.py::test_login_with_invalid_username[standard_user_1]` |

### TC-009 - Login with invalid password: wrong_password

| Field | Details |
|---|---|
| Test Case ID | TC-009 |
| Test Case Title | Login rejected for an incorrect password |
| Module | Module 1: Login and Authentication |
| Test Objective | Verify that an incorrect password is rejected for a valid username |
| Preconditions | Common environment preconditions met; login page open |
| Test Data | Username: `standard_user`; Password: `wrong_password` |
| Test Steps | 1. Enter the valid username.<br>2. Enter the incorrect password.<br>3. Click Login.<br>4. Read the error message. |
| Expected Result | Error message: "Epic sadface: Username and password do not match any user in this service"; user stays on the login page |
| Actual Result | The exact invalid-credentials error was displayed; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_login.py::test_login_with_invalid_password[wrong_password]` |

### TC-010 - Login with invalid password: secret_sauce1

| Field | Details |
|---|---|
| Test Case ID | TC-010 |
| Test Case Title | Login rejected for a near-match password |
| Module | Module 1: Login and Authentication |
| Test Objective | Verify that a password with an added character is rejected |
| Preconditions | Common environment preconditions met; login page open |
| Test Data | Username: `standard_user`; Password: `secret_sauce1` |
| Test Steps | 1. Enter the valid username.<br>2. Enter the near-match password.<br>3. Click Login.<br>4. Read the error message. |
| Expected Result | Error message: "Epic sadface: Username and password do not match any user in this service"; user stays on the login page |
| Actual Result | The exact invalid-credentials error was displayed; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_login.py::test_login_with_invalid_password[secret_sauce1]` |

### TC-011 - Login with both credentials empty

| Field | Details |
|---|---|
| Test Case ID | TC-011 |
| Test Case Title | Login rejected when username and password are both empty |
| Module | Module 1: Login and Authentication |
| Test Objective | Verify required-field validation when both fields are empty |
| Preconditions | Common environment preconditions met; login page open |
| Test Data | Username: empty; Password: empty |
| Test Steps | 1. Leave both fields empty.<br>2. Click Login.<br>3. Read the error message. |
| Expected Result | Error message: "Epic sadface: Username is required" |
| Actual Result | The exact username-required error was displayed; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_login.py::test_login_with_empty_credentials[both-empty]` |

### TC-012 - Login with empty username

| Field | Details |
|---|---|
| Test Case ID | TC-012 |
| Test Case Title | Login rejected when the username is empty |
| Module | Module 1: Login and Authentication |
| Test Objective | Verify username required-field validation |
| Preconditions | Common environment preconditions met; login page open |
| Test Data | Username: empty; Password: `secret_sauce` |
| Test Steps | 1. Leave the username empty.<br>2. Enter the password.<br>3. Click Login.<br>4. Read the error message. |
| Expected Result | Error message: "Epic sadface: Username is required" |
| Actual Result | The exact username-required error was displayed; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_login.py::test_login_with_empty_credentials[empty-username]` |

### TC-013 - Login with empty password

| Field | Details |
|---|---|
| Test Case ID | TC-013 |
| Test Case Title | Login rejected when the password is empty |
| Module | Module 1: Login and Authentication |
| Test Objective | Verify password required-field validation |
| Preconditions | Common environment preconditions met; login page open |
| Test Data | Username: `standard_user`; Password: empty |
| Test Steps | 1. Enter the username.<br>2. Leave the password empty.<br>3. Click Login.<br>4. Read the error message. |
| Expected Result | Error message: "Epic sadface: Password is required" |
| Actual Result | The exact password-required error was displayed; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_login.py::test_login_with_empty_credentials[empty-password]` |

### TC-014 - Login with locked_out_user

| Field | Details |
|---|---|
| Test Case ID | TC-014 |
| Test Case Title | Login rejected for the locked-out account |
| Module | Module 1: Login and Authentication |
| Test Objective | Verify that a locked account cannot authenticate |
| Preconditions | Common environment preconditions met; login page open |
| Test Data | Username: `locked_out_user`; Password: `secret_sauce` |
| Test Steps | 1. Enter the locked-out username.<br>2. Enter the password.<br>3. Click Login.<br>4. Read the error message. |
| Expected Result | Error message: "Epic sadface: Sorry, this user has been locked out."; user stays on the login page |
| Actual Result | The exact locked-out error was displayed; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_login.py::test_login_with_locked_out_user` |

### TC-015 - Login page UI elements

| Field | Details |
|---|---|
| Test Case ID | TC-015 |
| Test Case Title | Login page displays the expected UI elements |
| Module | Module 1: Login and Authentication |
| Test Objective | Verify the visible labels, placeholders, and password field type |
| Preconditions | Common environment preconditions met; login page open |
| Test Data | Expected logo: "Swag Labs"; expected button: "Login"; expected placeholders: "Username" and "Password" |
| Test Steps | 1. Read the logo text.<br>2. Read the Login button label.<br>3. Read both input placeholders.<br>4. Read the password input type. |
| Expected Result | Logo is "Swag Labs"; button label is "Login"; placeholders are "Username" and "Password"; password input type is "password" |
| Actual Result | All expected UI values matched; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_login.py::test_login_page_ui_elements` |

### TC-016 - Login with whitespace-only username

| Field | Details |
|---|---|
| Test Case ID | TC-016 |
| Test Case Title | Whitespace-only username is rejected |
| Module | Module 1: Login and Authentication |
| Test Objective | Verify boundary handling for a username containing only spaces |
| Preconditions | Common environment preconditions met; login page open |
| Test Data | Username: three spaces; Password: `secret_sauce` |
| Test Steps | 1. Enter three spaces as the username.<br>2. Enter the password.<br>3. Click Login.<br>4. Read the error message. |
| Expected Result | Error message: "Epic sadface: Username and password do not match any user in this service" |
| Actual Result | The whitespace username was rejected with the invalid-credentials error; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_login.py::test_login_with_whitespace_only_username` |

### TC-017 - Login with very long credentials

| Field | Details |
|---|---|
| Test Case ID | TC-017 |
| Test Case Title | 200-character credentials are rejected |
| Module | Module 1: Login and Authentication |
| Test Objective | Verify boundary handling for unusually long input values |
| Preconditions | Common environment preconditions met; login page open |
| Test Data | Username: 200 "a" characters; Password: 200 "b" characters |
| Test Steps | 1. Enter the 200-character username.<br>2. Enter the 200-character password.<br>3. Click Login.<br>4. Read the error message. |
| Expected Result | Error message: "Epic sadface: Username and password do not match any user in this service" |
| Actual Result | The long credentials were rejected with the invalid-credentials error; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_login.py::test_login_with_very_long_credentials` |

---

## Module 2: Product Inventory (TC-018 to TC-028)

### TC-018 - Inventory page loads with six products

| Field | Details |
|---|---|
| Test Case ID | TC-018 |
| Test Case Title | Inventory page loads and lists six products |
| Module | Module 2: Product Inventory |
| Test Objective | Verify the inventory page structure and product count |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded |
| Test Data | Expected product count: 6 |
| Test Steps | 1. Read the current URL.<br>2. Read the page title.<br>3. Check the inventory list is visible.<br>4. Count the products. |
| Expected Result | URL contains `inventory.html`; title is "Products"; inventory list is visible; exactly 6 products are shown |
| Actual Result | The inventory page displayed 6 products with the expected title and URL; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_inventory.py::test_inventory_page_loads` |

### TC-019 - Product names are displayed

| Field | Details |
|---|---|
| Test Case ID | TC-019 |
| Test Case Title | All six product names are displayed in default order |
| Module | Module 2: Product Inventory |
| Test Objective | Verify the exact product names and default A-Z order |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded |
| Test Data | Expected names: Sauce Labs Backpack, Sauce Labs Bike Light, Sauce Labs Bolt T-Shirt, Sauce Labs Fleece Jacket, Sauce Labs Onesie, Test.allTheThings() T-Shirt (Red) |
| Test Steps | 1. Read all product names in page order.<br>2. Compare with the expected list. |
| Expected Result | The six names appear in the expected A-Z order |
| Actual Result | All six names matched the expected order; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_inventory.py::test_product_names_are_displayed` |

### TC-020 - Product prices are displayed

| Field | Details |
|---|---|
| Test Case ID | TC-020 |
| Test Case Title | All product prices match the expected values |
| Module | Module 2: Product Inventory |
| Test Objective | Verify the price displayed for each product |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded |
| Test Data | Backpack 29.99, Bike Light 9.99, Bolt T-Shirt 15.99, Fleece Jacket 49.99, Onesie 7.99, Test.allTheThings() T-Shirt (Red) 15.99 |
| Test Steps | 1. Read the name and price of every product.<br>2. Compare each price with the expected value. |
| Expected Result | Every product price matches the expected value |
| Actual Result | All six prices matched; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_inventory.py::test_product_prices_are_displayed` |

### TC-021 - Product descriptions are displayed

| Field | Details |
|---|---|
| Test Case ID | TC-021 |
| Test Case Title | All product descriptions match the expected text |
| Module | Module 2: Product Inventory |
| Test Objective | Verify the description shown for each product |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded |
| Test Data | Expected description text for each of the six products, as defined in `tests/test_inventory.py` |
| Test Steps | 1. Read the name and description of every product.<br>2. Compare each description with the expected text. |
| Expected Result | Every product description matches the expected text exactly |
| Actual Result | All six descriptions matched; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_inventory.py::test_product_descriptions_are_displayed` |

### TC-022 - Cart badge is hidden when the cart is empty

| Field | Details |
|---|---|
| Test Case ID | TC-022 |
| Test Case Title | Empty cart shows no badge |
| Module | Module 2: Product Inventory |
| Test Objective | Verify the cart badge state for an empty cart |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded; cart empty |
| Test Data | Expected badge count: 0 |
| Test Steps | 1. Check whether the cart badge is displayed.<br>2. Read the cart badge count. |
| Expected Result | Badge is not displayed; badge count is 0 |
| Actual Result | The badge was hidden and the count was 0; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_inventory.py::test_cart_badge_is_hidden_when_cart_is_empty` |

### TC-023 - Add a single product to the cart

| Field | Details |
|---|---|
| Test Case ID | TC-023 |
| Test Case Title | Add Sauce Labs Backpack to the cart from inventory |
| Module | Module 2: Product Inventory |
| Test Objective | Verify single-product add behavior and button state |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded |
| Test Data | Product: Sauce Labs Backpack; expected badge: 1 |
| Test Steps | 1. Click Add to cart for Sauce Labs Backpack.<br>2. Wait for the badge to show 1.<br>3. Read the button label for the product. |
| Expected Result | Badge shows 1; the product button changes to "Remove" |
| Actual Result | Badge showed 1 and the button changed to Remove; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_inventory.py::test_add_single_product_to_cart` |

### TC-024 - Add multiple products to the cart

| Field | Details |
|---|---|
| Test Case ID | TC-024 |
| Test Case Title | Add three products to the cart from inventory |
| Module | Module 2: Product Inventory |
| Test Objective | Verify multiple-product add behavior |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded |
| Test Data | Products: Sauce Labs Backpack, Sauce Labs Bike Light, Sauce Labs Onesie; expected badge: 3 |
| Test Steps | 1. Add each of the three products.<br>2. Wait for the badge to show 3.<br>3. Read each product button label. |
| Expected Result | Badge shows 3; all three product buttons change to "Remove" |
| Actual Result | Badge showed 3 and all three buttons changed to Remove; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_inventory.py::test_add_multiple_products_to_cart` |

### TC-025 - Remove a product from the inventory page

| Field | Details |
|---|---|
| Test Case ID | TC-025 |
| Test Case Title | Remove Sauce Labs Backpack from inventory |
| Module | Module 2: Product Inventory |
| Test Objective | Verify removal behavior and button state on the inventory page |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded |
| Test Data | Products: Sauce Labs Backpack and Sauce Labs Bike Light; expected badge after removal: 1 |
| Test Steps | 1. Add Backpack and Bike Light; wait for badge 2.<br>2. Click Remove for Backpack.<br>3. Wait for badge 1.<br>4. Read both button labels. |
| Expected Result | Badge shows 1; Backpack button returns to "Add to cart"; Bike Light remains "Remove" |
| Actual Result | Badge returned to 1 and the button states matched expectations; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_inventory.py::test_remove_product_from_inventory` |

### TC-026 - Inventory UI elements

| Field | Details |
|---|---|
| Test Case ID | TC-026 |
| Test Case Title | Inventory page displays the expected UI elements |
| Module | Module 2: Product Inventory |
| Test Objective | Verify the title, sorting options, cart link, and menu button |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded |
| Test Data | Expected title: "Products"; expected sort options: Name (A to Z), Name (Z to A), Price (low to high), Price (high to low) |
| Test Steps | 1. Read the page title.<br>2. Read all sorting option labels.<br>3. Check the cart link is visible.<br>4. Check the menu button is visible. |
| Expected Result | Title is "Products"; all four sort options are present in the expected order; cart link and menu button are visible |
| Actual Result | All UI elements matched; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_inventory.py::test_inventory_ui_elements` |

### TC-027 - Product data integrity

| Field | Details |
|---|---|
| Test Case ID | TC-027 |
| Test Case Title | Product data is complete and unique |
| Module | Module 2: Product Inventory |
| Test Objective | Validate product name uniqueness, positive prices, and non-empty descriptions |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded |
| Test Data | Expected product count: 6 |
| Test Steps | 1. Read all product data.<br>2. Check there are 6 unique names.<br>3. Check every price is greater than 0.<br>4. Check every description is non-empty. |
| Expected Result | 6 unique names; all prices above 0; all descriptions non-empty |
| Actual Result | All data-integrity checks passed; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_inventory.py::test_product_data_integrity` |

### TC-028 - Add all products to the cart

| Field | Details |
|---|---|
| Test Case ID | TC-028 |
| Test Case Title | Add all six products to the cart (upper boundary) |
| Module | Module 2: Product Inventory |
| Test Objective | Verify the cart badge at the maximum product quantity |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded |
| Test Data | All six products; expected badge: 6 |
| Test Steps | 1. Add every product on the page.<br>2. Wait for the badge to show 6.<br>3. Read every product button label. |
| Expected Result | Badge shows 6; all six buttons change to "Remove" |
| Actual Result | Badge showed 6 and all buttons changed to Remove; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_inventory.py::test_add_all_products_to_cart` |

---

## Module 3: Product Sorting (TC-029 to TC-032)

### TC-029 - Sort products by name A to Z

| Field | Details |
|---|---|
| Test Case ID | TC-029 |
| Test Case Title | Sort products by name from A to Z |
| Module | Module 3: Product Sorting |
| Test Objective | Verify ascending alphabetical sorting |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded |
| Test Data | Sort option: "Name (A to Z)"; expected order: Backpack, Bike Light, Bolt T-Shirt, Fleece Jacket, Onesie, Test.allTheThings() T-Shirt (Red) |
| Test Steps | 1. Select "Name (A to Z)".<br>2. Read the product names in page order. |
| Expected Result | Product names appear in ascending A-Z order |
| Actual Result | The order matched the expected A-Z sequence; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_inventory.py::test_sort_products_by_name[name-a-to-z]` |

### TC-030 - Sort products by name Z to A

| Field | Details |
|---|---|
| Test Case ID | TC-030 |
| Test Case Title | Sort products by name from Z to A |
| Module | Module 3: Product Sorting |
| Test Objective | Verify descending alphabetical sorting |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded |
| Test Data | Sort option: "Name (Z to A)"; expected order: Test.allTheThings() T-Shirt (Red), Onesie, Fleece Jacket, Bolt T-Shirt, Bike Light, Backpack |
| Test Steps | 1. Select "Name (Z to A)".<br>2. Read the product names in page order. |
| Expected Result | Product names appear in descending Z-A order |
| Actual Result | The order matched the expected Z-A sequence; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_inventory.py::test_sort_products_by_name[name-z-to-a]` |

### TC-031 - Sort products by price low to high

| Field | Details |
|---|---|
| Test Case ID | TC-031 |
| Test Case Title | Sort products by price from low to high |
| Module | Module 3: Product Sorting |
| Test Objective | Verify ascending price sorting and resulting name order |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded |
| Test Data | Sort option: "Price (low to high)"; expected order: Onesie 7.99, Bike Light 9.99, Bolt T-Shirt 15.99, Test.allTheThings() T-Shirt (Red) 15.99, Backpack 29.99, Fleece Jacket 49.99 |
| Test Steps | 1. Select "Price (low to high)".<br>2. Read the product names in page order.<br>3. Read the prices and check ascending order. |
| Expected Result | Names match the expected order; prices are sorted ascending |
| Actual Result | Names and prices matched ascending order; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_inventory.py::test_sort_products_by_price[price-low-to-high]` |

### TC-032 - Sort products by price high to low

| Field | Details |
|---|---|
| Test Case ID | TC-032 |
| Test Case Title | Sort products by price from high to low |
| Module | Module 3: Product Sorting |
| Test Objective | Verify descending price sorting and resulting name order |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded |
| Test Data | Sort option: "Price (high to low)"; expected order: Fleece Jacket 49.99, Backpack 29.99, Bolt T-Shirt 15.99, Test.allTheThings() T-Shirt (Red) 15.99, Bike Light 9.99, Onesie 7.99 |
| Test Steps | 1. Select "Price (high to low)".<br>2. Read the product names in page order.<br>3. Read the prices and check descending order. |
| Expected Result | Names match the expected order; prices are sorted descending |
| Actual Result | Names and prices matched descending order; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_inventory.py::test_sort_products_by_price[price-high-to-low]` |

---

## Module 4: Shopping Cart (TC-033 to TC-040)

### TC-033 - Open an empty shopping cart

| Field | Details |
|---|---|
| Test Case ID | TC-033 |
| Test Case Title | Empty cart page opens with zero items |
| Module | Module 4: Shopping Cart |
| Test Objective | Verify the empty cart state |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded; cart empty |
| Test Data | Expected item count: 0 |
| Test Steps | 1. Open the cart.<br>2. Read the current URL.<br>3. Count the cart items.<br>4. Read the badge count. |
| Expected Result | URL contains `cart.html`; item count is 0; badge count is 0 |
| Actual Result | The empty cart showed 0 items and no badge; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_cart.py::test_open_empty_shopping_cart` |

### TC-034 - Selected products are shown in the cart

| Field | Details |
|---|---|
| Test Case ID | TC-034 |
| Test Case Title | Cart displays the selected products with correct data |
| Module | Module 4: Shopping Cart |
| Test Objective | Verify cart contents after adding products |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded |
| Test Data | Products: Sauce Labs Backpack 29.99, Sauce Labs Onesie 7.99 |
| Test Steps | 1. Add Backpack and Onesie.<br>2. Wait for badge 2.<br>3. Open the cart.<br>4. Read names, prices, quantities, and badge. |
| Expected Result | Both products are shown with correct names and prices; quantity is 1 each; badge is 2 |
| Actual Result | The cart showed both products with the expected data and badge 2; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_cart.py::test_selected_products_are_shown_in_cart` |

### TC-035 - Remove one product from the cart

| Field | Details |
|---|---|
| Test Case ID | TC-035 |
| Test Case Title | Remove Sauce Labs Backpack from the cart |
| Module | Module 4: Shopping Cart |
| Test Objective | Verify single-item removal from the cart |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded |
| Test Data | Products: Sauce Labs Backpack and Sauce Labs Bike Light |
| Test Steps | 1. Add Backpack and Bike Light.<br>2. Open the cart and wait for 2 items.<br>3. Click Remove for Backpack.<br>4. Wait for 1 item.<br>5. Read remaining product names and badge. |
| Expected Result | Only Bike Light remains; badge shows 1 |
| Actual Result | Backpack was removed, Bike Light remained, and the badge showed 1; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_cart.py::test_remove_product_from_cart` |

### TC-036 - Remove all products from the cart

| Field | Details |
|---|---|
| Test Case ID | TC-036 |
| Test Case Title | Remove all items from the cart |
| Module | Module 4: Shopping Cart |
| Test Objective | Verify that the cart can be emptied completely |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded |
| Test Data | Products: Sauce Labs Backpack and Sauce Labs Onesie |
| Test Steps | 1. Add Backpack and Onesie.<br>2. Open the cart and wait for 2 items.<br>3. Remove both products.<br>4. Wait for 0 items.<br>5. Read the badge count. |
| Expected Result | Cart shows 0 items; badge is hidden or shows 0 |
| Actual Result | Both products were removed and the cart badge cleared; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_cart.py::test_remove_all_products_from_cart` |

### TC-037 - Continue shopping returns to inventory

| Field | Details |
|---|---|
| Test Case ID | TC-037 |
| Test Case Title | Continue Shopping returns to the inventory page |
| Module | Module 4: Shopping Cart |
| Test Objective | Verify cart navigation back to inventory while preserving the cart |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded |
| Test Data | Product: Sauce Labs Backpack |
| Test Steps | 1. Add Backpack and wait for badge 1.<br>2. Open the cart and wait for 1 item.<br>3. Click Continue Shopping.<br>4. Read the URL, product count, and badge. |
| Expected Result | Inventory page opens with 6 products; badge remains 1 |
| Actual Result | The inventory page opened with 6 products and the badge was preserved; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_cart.py::test_continue_shopping_returns_to_inventory` |

### TC-038 - Proceed to checkout from the cart

| Field | Details |
|---|---|
| Test Case ID | TC-038 |
| Test Case Title | Checkout button navigates to customer information |
| Module | Module 4: Shopping Cart |
| Test Objective | Verify navigation from the cart to checkout step one |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded |
| Test Data | Product: Sauce Labs Backpack |
| Test Steps | 1. Add Backpack and wait for badge 1.<br>2. Open the cart and wait for 1 item.<br>3. Click Checkout.<br>4. Read the current URL. |
| Expected Result | URL contains `checkout-step-one.html` |
| Actual Result | The checkout information page opened; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_cart.py::test_proceed_to_checkout` |

### TC-039 - Cart UI elements

| Field | Details |
|---|---|
| Test Case ID | TC-039 |
| Test Case Title | Cart page displays the expected labels and buttons |
| Module | Module 4: Shopping Cart |
| Test Objective | Verify cart page UI elements |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded; one product added |
| Test Data | Expected labels: "QTY" and "Description"; expected buttons: Continue Shopping and Checkout |
| Test Steps | 1. Add Backpack and open the cart.<br>2. Read the QTY and Description labels.<br>3. Check both action buttons are visible. |
| Expected Result | Labels are "QTY" and "Description"; Continue Shopping and Checkout are visible |
| Actual Result | All cart UI elements matched; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_cart.py::test_cart_ui_elements` |

### TC-040 - Badge disappears when the last item is removed

| Field | Details |
|---|---|
| Test Case ID | TC-040 |
| Test Case Title | Removing the only cart item clears the badge |
| Module | Module 4: Shopping Cart |
| Test Objective | Verify the lower boundary of the cart badge |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded |
| Test Data | Product: Sauce Labs Backpack |
| Test Steps | 1. Add Backpack and wait for badge 1.<br>2. Open the cart and wait for 1 item.<br>3. Remove Backpack.<br>4. Wait for 0 items.<br>5. Read the item count and badge count. |
| Expected Result | Cart shows 0 items; badge is hidden or shows 0 |
| Actual Result | The cart emptied and the badge disappeared; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_cart.py::test_badge_disappears_when_last_item_is_removed` |

---

## Module 5: Checkout Information (TC-041 to TC-050)

### TC-041 - Checkout information page loads

| Field | Details |
|---|---|
| Test Case ID | TC-041 |
| Test Case Title | Checkout step one loads with all input fields |
| Module | Module 5: Checkout Information |
| Test Objective | Verify the checkout information page structure |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; Backpack and Bike Light in cart; checkout step one opened |
| Test Data | Expected title: "Checkout: Your Information" |
| Test Steps | 1. Open checkout from the cart.<br>2. Read the URL and page title.<br>3. Check the first name, last name, and postal code inputs are visible. |
| Expected Result | URL contains `checkout-step-one.html`; title is "Checkout: Your Information"; all three inputs are visible |
| Actual Result | The checkout page loaded with the expected title and fields; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_checkout.py::test_checkout_page_loads` |

### TC-042 - Valid customer information continues to overview

| Field | Details |
|---|---|
| Test Case ID | TC-042 |
| Test Case Title | Valid customer information proceeds to checkout overview |
| Module | Module 5: Checkout Information |
| Test Objective | Verify successful form submission |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; two products in cart; checkout step one open |
| Test Data | First name: Juan; Last name: Dela Cruz; Postal code: 1000 |
| Test Steps | 1. Fill in the three fields.<br>2. Click Continue.<br>3. Wait for the overview page.<br>4. Read the URL and title. |
| Expected Result | URL contains `checkout-step-two.html`; title is "Checkout: Overview" |
| Actual Result | The overview page opened with the expected title and URL; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_checkout.py::test_valid_customer_information_continues_to_overview` |

### TC-043 - Checkout requires a first name

| Field | Details |
|---|---|
| Test Case ID | TC-043 |
| Test Case Title | Checkout rejected when the first name is empty |
| Module | Module 5: Checkout Information |
| Test Objective | Verify first-name required-field validation |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; two products in cart; checkout step one open |
| Test Data | First name: empty; Last name: Dela Cruz; Postal code: 1000 |
| Test Steps | 1. Leave the first name empty.<br>2. Fill the last name and postal code.<br>3. Click Continue.<br>4. Read the error and URL. |
| Expected Result | Error "Error: First Name is required"; page remains `checkout-step-one.html` |
| Actual Result | The first-name error was displayed and navigation was blocked; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_checkout.py::test_checkout_requires_customer_information[empty-first-name]` |

### TC-044 - Checkout requires a last name

| Field | Details |
|---|---|
| Test Case ID | TC-044 |
| Test Case Title | Checkout rejected when the last name is empty |
| Module | Module 5: Checkout Information |
| Test Objective | Verify last-name required-field validation |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; two products in cart; checkout step one open |
| Test Data | First name: Juan; Last name: empty; Postal code: 1000 |
| Test Steps | 1. Fill the first name and postal code.<br>2. Leave the last name empty.<br>3. Click Continue.<br>4. Read the error and URL. |
| Expected Result | Error "Error: Last Name is required"; page remains `checkout-step-one.html` |
| Actual Result | The last-name error was displayed and navigation was blocked; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_checkout.py::test_checkout_requires_customer_information[empty-last-name]` |

### TC-045 - Checkout requires a postal code

| Field | Details |
|---|---|
| Test Case ID | TC-045 |
| Test Case Title | Checkout rejected when the postal code is empty |
| Module | Module 5: Checkout Information |
| Test Objective | Verify postal-code required-field validation |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; two products in cart; checkout step one open |
| Test Data | First name: Juan; Last name: Dela Cruz; Postal code: empty |
| Test Steps | 1. Fill the first and last names.<br>2. Leave the postal code empty.<br>3. Click Continue.<br>4. Read the error and URL. |
| Expected Result | Error "Error: Postal Code is required"; page remains `checkout-step-one.html` |
| Actual Result | The postal-code error was displayed and navigation was blocked; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_checkout.py::test_checkout_requires_customer_information[empty-postal-code]` |

### TC-046 - Checkout with all fields empty

| Field | Details |
|---|---|
| Test Case ID | TC-046 |
| Test Case Title | Checkout rejected when all customer fields are empty |
| Module | Module 5: Checkout Information |
| Test Objective | Verify validation order when the form is submitted empty |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; two products in cart; checkout step one open |
| Test Data | First name: empty; Last name: empty; Postal code: empty |
| Test Steps | 1. Leave all fields empty.<br>2. Click Continue.<br>3. Read the error and URL. |
| Expected Result | Error "Error: First Name is required"; page remains `checkout-step-one.html` |
| Actual Result | The first-name error was displayed first and navigation was blocked; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_checkout.py::test_checkout_requires_customer_information[all-fields-empty]` |

### TC-047 - Cancel checkout returns to the cart

| Field | Details |
|---|---|
| Test Case ID | TC-047 |
| Test Case Title | Cancel on checkout information returns to the cart |
| Module | Module 5: Checkout Information |
| Test Objective | Verify checkout cancellation behavior |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; two products in cart; checkout step one open |
| Test Data | Products: Backpack and Bike Light |
| Test Steps | 1. Click Cancel.<br>2. Wait for the cart page.<br>3. Read the URL and item count. |
| Expected Result | URL contains `cart.html`; the cart still shows both products |
| Actual Result | The cart reopened with both products; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_checkout.py::test_cancel_returns_to_cart` |

### TC-048 - Checkout overview shows selected products

| Field | Details |
|---|---|
| Test Case ID | TC-048 |
| Test Case Title | Checkout overview lists the selected products correctly |
| Module | Module 5: Checkout Information |
| Test Objective | Verify the product summary after entering valid customer information |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; two products in cart; checkout step one open |
| Test Data | Products: Sauce Labs Backpack 29.99, Sauce Labs Bike Light 9.99 |
| Test Steps | 1. Fill valid customer information.<br>2. Click Continue and wait for overview.<br>3. Read product names, prices, and quantities. |
| Expected Result | Both products are listed with correct names and prices; quantity is 1 each |
| Actual Result | The overview listed both products with correct data; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_checkout.py::test_checkout_overview_shows_selected_products` |

### TC-049 - Cancel overview returns to inventory

| Field | Details |
|---|---|
| Test Case ID | TC-049 |
| Test Case Title | Cancel on checkout overview returns to the inventory page |
| Module | Module 5: Checkout Information |
| Test Objective | Verify overview cancellation behavior |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; two products in cart; checkout overview open |
| Test Data | Products: Backpack and Bike Light |
| Test Steps | 1. Click Cancel on the overview.<br>2. Wait for the inventory page.<br>3. Read the URL and product count. |
| Expected Result | URL contains `inventory.html`; inventory shows 6 products |
| Actual Result | The inventory page reopened with 6 products; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_checkout.py::test_overview_cancel_returns_to_inventory` |

### TC-050 - Checkout accepts an alphanumeric postal code

| Field | Details |
|---|---|
| Test Case ID | TC-050 |
| Test Case Title | Alphanumeric postal code is accepted |
| Module | Module 5: Checkout Information |
| Test Objective | Verify data validation for a non-numeric postal code |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; two products in cart; checkout step one open |
| Test Data | First name: Juan; Last name: Dela Cruz; Postal code: ABCDE |
| Test Steps | 1. Fill in the customer information with postal code ABCDE.<br>2. Click Continue.<br>3. Wait for the overview page. |
| Expected Result | URL contains `checkout-step-two.html` |
| Actual Result | The alphanumeric postal code was accepted and the overview opened; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_checkout.py::test_checkout_accepts_alphanumeric_postal_code` |

---

## Module 6: Order Overview and Completion (TC-051 to TC-057)

### TC-051 - Overview lists the selected products

| Field | Details |
|---|---|
| Test Case ID | TC-051 |
| Test Case Title | Order overview lists the three selected products |
| Module | Module 6: Order Overview and Completion |
| Test Objective | Verify the final product summary before purchase |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; Backpack, Bike Light, and Onesie in cart; customer information submitted; overview open |
| Test Data | Products: Sauce Labs Backpack 29.99, Sauce Labs Bike Light 9.99, Sauce Labs Onesie 7.99 |
| Test Steps | 1. Read all products on the overview.<br>2. Compare names, prices, and quantities. |
| Expected Result | All three products are listed with correct names and prices; quantity is 1 each |
| Actual Result | The overview listed all three products with correct data; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_order.py::test_overview_lists_selected_products` |

### TC-052 - Item subtotal matches product prices

| Field | Details |
|---|---|
| Test Case ID | TC-052 |
| Test Case Title | Item subtotal equals the sum of product prices |
| Module | Module 6: Order Overview and Completion |
| Test Objective | Verify subtotal calculation |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; three products in cart; overview open |
| Test Data | Product prices: 29.99 + 9.99 + 7.99 = 47.97 |
| Test Steps | 1. Read the item subtotal.<br>2. Compare with 47.97 and with the sum of product prices. |
| Expected Result | Subtotal equals 47.97 within 0.001 |
| Actual Result | The subtotal matched 47.97; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_order.py::test_item_subtotal_matches_product_prices` |

### TC-053 - Tax is eight percent of the subtotal

| Field | Details |
|---|---|
| Test Case ID | TC-053 |
| Test Case Title | Tax equals 8 percent of the item subtotal |
| Module | Module 6: Order Overview and Completion |
| Test Objective | Verify tax calculation |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; three products in cart; overview open |
| Test Data | Subtotal 47.97; expected tax 3.84 (8 percent) |
| Test Steps | 1. Read the item subtotal and tax.<br>2. Calculate 8 percent of the subtotal.<br>3. Compare with the displayed tax. |
| Expected Result | Tax equals subtotal multiplied by 0.08 within 0.01 |
| Actual Result | The tax matched 8 percent of the subtotal within tolerance; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_order.py::test_tax_is_eight_percent_of_subtotal` |

### TC-054 - Total equals subtotal plus tax

| Field | Details |
|---|---|
| Test Case ID | TC-054 |
| Test Case Title | Order total equals subtotal plus tax |
| Module | Module 6: Order Overview and Completion |
| Test Objective | Verify total calculation |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; three products in cart; overview open |
| Test Data | Subtotal 47.97; tax 3.84; expected total 51.81 |
| Test Steps | 1. Read subtotal, tax, and total.<br>2. Check total equals subtotal plus tax.<br>3. Check total equals 51.81 within 0.01. |
| Expected Result | Total equals 51.81 and equals subtotal plus tax within 0.01 |
| Actual Result | The total matched 51.81 and subtotal plus tax; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_order.py::test_total_equals_subtotal_plus_tax` |

### TC-055 - Finish order shows confirmation

| Field | Details |
|---|---|
| Test Case ID | TC-055 |
| Test Case Title | Finish completes the order and shows confirmation |
| Module | Module 6: Order Overview and Completion |
| Test Objective | Verify order completion navigation and header |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; three products in cart; overview open |
| Test Data | None beyond the prepared order |
| Test Steps | 1. Click Finish.<br>2. Wait for the completion page.<br>3. Read the URL, title, and header. |
| Expected Result | URL contains `checkout-complete.html`; title is "Checkout: Complete!"; header is "Thank you for your order!" |
| Actual Result | The completion page opened with the expected title and header; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_order.py::test_finish_order_shows_confirmation` |

### TC-056 - Order confirmation message

| Field | Details |
|---|---|
| Test Case ID | TC-056 |
| Test Case Title | Confirmation page shows the expected dispatch message |
| Module | Module 6: Order Overview and Completion |
| Test Objective | Verify the confirmation text |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; three products in cart; overview open |
| Test Data | Expected message: "Your order has been dispatched, and will arrive just as fast as the pony can get there!" |
| Test Steps | 1. Click Finish.<br>2. Wait for the completion page.<br>3. Read the confirmation text. |
| Expected Result | The confirmation text matches the expected message exactly |
| Actual Result | The exact confirmation message was displayed; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_order.py::test_order_confirmation_message` |

### TC-057 - Back Home returns to inventory

| Field | Details |
|---|---|
| Test Case ID | TC-057 |
| Test Case Title | Back Home returns to inventory with an empty cart |
| Module | Module 6: Order Overview and Completion |
| Test Objective | Verify post-order navigation and cart reset |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; three products in cart; overview open |
| Test Data | None beyond the prepared order |
| Test Steps | 1. Finish the order.<br>2. Wait for the completion page.<br>3. Click Back Home.<br>4. Read the URL, product count, and badge state. |
| Expected Result | Inventory page opens with 6 products; the cart badge is hidden and the count is 0 |
| Actual Result | The inventory page reopened with 6 products and an empty cart; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_order.py::test_back_home_returns_to_inventory` |

---

## Module 7: Logout and Session Management (TC-058 to TC-061)

### TC-058 - Logout returns to the login page

| Field | Details |
|---|---|
| Test Case ID | TC-058 |
| Test Case Title | Logout ends the session and returns to login |
| Module | Module 7: Logout and Session Management |
| Test Objective | Verify logout navigation |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded |
| Test Data | None |
| Test Steps | 1. Open the menu.<br>2. Click Logout.<br>3. Read the URL and check the username field is visible. |
| Expected Result | Login page is displayed; URL does not contain `inventory.html` |
| Actual Result | Logout returned to the login page and the username field was visible; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_logout.py::test_logout_returns_to_login_page` |

### TC-059 - Menu shows the expected links

| Field | Details |
|---|---|
| Test Case ID | TC-059 |
| Test Case Title | Side menu displays the expected navigation links |
| Module | Module 7: Logout and Session Management |
| Test Objective | Verify the menu contents |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded |
| Test Data | Expected links: All Items, Reset App State, Logout |
| Test Steps | 1. Open the menu.<br>2. Check each expected link is visible. |
| Expected Result | All Items, Reset App State, and Logout are visible |
| Actual Result | All three menu links were visible; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_logout.py::test_menu_shows_expected_links` |

### TC-060 - Logged-out user cannot access inventory

| Field | Details |
|---|---|
| Test Case ID | TC-060 |
| Test Case Title | Direct inventory access is blocked after logout |
| Module | Module 7: Logout and Session Management |
| Test Objective | Verify session protection |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded |
| Test Data | Protected URL: `https://www.saucedemo.com/inventory.html` |
| Test Steps | 1. Log out.<br>2. Navigate directly to the inventory URL.<br>3. Read the error message. |
| Expected Result | Error message: "Epic sadface: You can only access '/inventory.html' when you are logged in." |
| Actual Result | The session error was displayed; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_logout.py::test_logged_out_user_cannot_access_inventory` |

### TC-061 - Login again after logout

| Field | Details |
|---|---|
| Test Case ID | TC-061 |
| Test Case Title | User can log in again after logout |
| Module | Module 7: Logout and Session Management |
| Test Objective | Verify that logout does not prevent a new session |
| Preconditions | Common environment preconditions met; logged in as `standard_user`; inventory page loaded |
| Test Data | Username: `standard_user`; Password: `secret_sauce` |
| Test Steps | 1. Log out.<br>2. Enter valid credentials.<br>3. Click Login.<br>4. Wait for inventory and count products. |
| Expected Result | Inventory page opens with 6 products |
| Actual Result | Login succeeded again and the inventory page showed 6 products; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_logout.py::test_login_again_after_logout` |

---

## Module 8: Regression and End-to-End Testing (TC-062 to TC-063)

### TC-062 - Full purchase flow end to end

| Field | Details |
|---|---|
| Test Case ID | TC-062 |
| Test Case Title | Complete purchase from login to order confirmation and home |
| Module | Module 8: Regression and End-to-End Testing |
| Test Objective | Verify the complete business-critical purchase path |
| Preconditions | Common environment preconditions met; fresh browser session |
| Test Data | Products: Backpack, Bike Light, Onesie; customer: Juan / Dela Cruz / 1000; expected total 51.81 |
| Test Steps | 1. Log in as `standard_user`.<br>2. Add the three products and wait for badge 3.<br>3. Open the cart and verify the products.<br>4. Proceed to checkout and submit customer information.<br>5. Verify the overview total.<br>6. Finish the order and verify the confirmation header.<br>7. Return home and verify the cart is empty. |
| Expected Result | Every step succeeds; total is 51.81; confirmation header is "Thank you for your order!"; cart is empty after returning home |
| Actual Result | The full flow completed successfully with the expected total and confirmation; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_regression.py::test_full_purchase_flow` |

### TC-063 - Login, logout, and login again end to end

| Field | Details |
|---|---|
| Test Case ID | TC-063 |
| Test Case Title | Session cycle: login, logout, and login again |
| Module | Module 8: Regression and End-to-End Testing |
| Test Objective | Verify session lifecycle behavior end to end |
| Preconditions | Common environment preconditions met; fresh browser session |
| Test Data | Username: `standard_user`; Password: `secret_sauce` |
| Test Steps | 1. Log in as `standard_user`.<br>2. Log out and verify the login page.<br>3. Log in again.<br>4. Verify the inventory page, product count, and badge state. |
| Expected Result | Both logins succeed; final inventory shows 6 products; cart badge is hidden |
| Actual Result | The session cycle completed successfully; the automated test passed in the final run |
| Status | Pass |
| Automation Reference | `tests/test_regression.py::test_login_logout_login_flow` |

---

## Documented impaired-account behavior (exploratory, not part of the 63 automated cases)

The following behaviors are real application defects reproduced with the defect exploration scripts. They are intentionally excluded from the automated pass/fail suite so that known impairments do not mask regressions. They are not assigned Pass or Fail status in this document; see `reports/defect_report.md` for reproduction steps and evidence.

| Defect | Account | Observed behavior | Expected behavior | Severity |
|---|---|---|---|---|
| DEF-001 | `problem_user` | All six product images use the same `sl-404` placeholder | Each product shows its own image | Medium |
| DEF-002 | `problem_user` | Sorting does not change product order | Products reorder according to the selected sort | High |
| DEF-003 | `problem_user` | Add to cart does nothing for all products | Product is added and the badge updates | Critical |
| DEF-004 | `error_user` | Add to cart fails for 4 of 6 products | Every product can be added | Critical |
| DEF-005 | `error_user` | Remove from cart does not remove the item | Item is removed and the badge updates | High |
| DEF-006 | `error_user` | Checkout button does not navigate | Checkout information page opens | Critical |
| DEF-007 | `visual_user` | Prices change on every page load | Prices remain stable | Critical |
| DEF-008 | `visual_user` | Backpack image is the 404 placeholder | Correct product image is shown | Medium |
| DEF-009 | `visual_user` | Cart badge misaligned and image oversized | Layout matches the standard account | Medium |

The `performance_glitch_user` account is intentionally slow; the login test succeeds within the explicit wait limit, so the slowness is recorded as expected behavior, not a defect.

## Traceability summary

| Test file | Automated tests | Test case range |
|---|---|---|
| `tests/test_smoke.py` | 1 | TC-001 |
| `tests/test_login.py` | 16 | TC-002 to TC-017 |
| `tests/test_inventory.py` | 15 | TC-018 to TC-032 (11 inventory, 4 sorting) |
| `tests/test_cart.py` | 8 | TC-033 to TC-040 |
| `tests/test_checkout.py` | 10 | TC-041 to TC-050 |
| `tests/test_order.py` | 7 | TC-051 to TC-057 |
| `tests/test_logout.py` | 4 | TC-058 to TC-061 |
| `tests/test_regression.py` | 2 | TC-062 to TC-063 |
| **Total** | **63** | |

## Notes

- All 63 cases are automated with pytest and Selenium WebDriver; no manual-only cases are included.
- Parametrized inputs are separate test cases: 5 valid logins, 2 invalid usernames, 2 invalid passwords, 3 empty-credential combinations, 4 sorting modes, and 4 checkout validation combinations.
- The final report in `reports/test_report.html` is the evidence for every Pass status; no result was invented for this document.
- Defect evidence is kept separate from the regression suite to distinguish intentional account impairments from unexpected failures.
