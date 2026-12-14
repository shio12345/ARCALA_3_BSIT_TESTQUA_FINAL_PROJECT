# Test Cases - SauceDemo UI Automation

63 automated test cases executed by pytest. All cases passed in the final full run on 15 December 2026 (report: `reports/test_report.html`).

Type key: POS = positive, NEG = negative, BND = boundary, UI = interface, DAT = data validation, SMK = smoke, E2E = end-to-end regression.

## Smoke (1)

| ID | Test | Type | Expected result |
|---|---|---|---|
| TC-SMK-001 | `test_saucedemo_homepage_loads` | SMK | Login page loads at the base URL; page title contains "Swag Labs"; username field is visible |

## Login and Authentication (16)

| ID | Test | Type | Expected result |
|---|---|---|---|
| TC-LGN-001 | `test_login_with_valid_credentials[standard_user]` | POS | Login succeeds and inventory page is reached |
| TC-LGN-002 | `test_login_with_valid_credentials[problem_user]` | POS | Login succeeds and inventory page is reached |
| TC-LGN-003 | `test_login_with_valid_credentials[performance_glitch_user]` | POS | Login succeeds within the wait limit and inventory page is reached |
| TC-LGN-004 | `test_login_with_valid_credentials[error_user]` | POS | Login succeeds and inventory page is reached |
| TC-LGN-005 | `test_login_with_valid_credentials[visual_user]` | POS | Login succeeds and inventory page is reached |
| TC-LGN-006 | `test_login_with_invalid_username[invalid_user]` | NEG | Error: "Epic sadface: Username and password do not match any user in this service" |
| TC-LGN-007 | `test_login_with_invalid_username[standard_user_1]` | NEG | Same invalid credentials error is shown |
| TC-LGN-008 | `test_login_with_invalid_password[wrong_password]` | NEG | Same invalid credentials error is shown |
| TC-LGN-009 | `test_login_with_invalid_password[secret_sauce1]` | NEG | Same invalid credentials error is shown |
| TC-LGN-010 | `test_login_with_empty_credentials[both-empty]` | NEG | Error: "Epic sadface: Username is required" |
| TC-LGN-011 | `test_login_with_empty_credentials[empty-username]` | NEG | Error: "Epic sadface: Username is required" |
| TC-LGN-012 | `test_login_with_empty_credentials[empty-password]` | NEG | Error: "Epic sadface: Password is required" |
| TC-LGN-013 | `test_login_with_locked_out_user` | NEG | Error: "Epic sadface: Sorry, this user has been locked out." |
| TC-LGN-014 | `test_login_page_ui_elements` | UI | Logo text "Swag Labs"; Login button label "Login"; placeholders Username and Password; password field type is password |
| TC-LGN-015 | `test_login_with_whitespace_only_username` | BND | Whitespace-only username is rejected with the invalid credentials error |
| TC-LGN-016 | `test_login_with_very_long_credentials` | BND | 200-character username and password are rejected with the invalid credentials error |

## Product Inventory (15)

| ID | Test | Type | Expected result |
|---|---|---|---|
| TC-INV-001 | `test_inventory_page_loads` | POS | Inventory URL, title "Products", inventory list visible, exactly 6 products |
| TC-INV-002 | `test_product_names_are_displayed` | POS | All 6 product names match the expected list in A-Z order |
| TC-INV-003 | `test_product_prices_are_displayed` | POS | Every product price matches the expected value |
| TC-INV-004 | `test_product_descriptions_are_displayed` | POS | Every product description matches the expected text |
| TC-INV-005 | `test_sort_products_by_name[name-a-to-z]` | POS | Sorting A-Z orders names ascending |
| TC-INV-006 | `test_sort_products_by_name[name-z-to-a]` | POS | Sorting Z-A orders names descending |
| TC-INV-007 | `test_sort_products_by_price[price-low-to-high]` | POS | Products ordered by ascending price with matching names |
| TC-INV-008 | `test_sort_products_by_price[price-high-to-low]` | POS | Products ordered by descending price with matching names |
| TC-INV-009 | `test_cart_badge_is_hidden_when_cart_is_empty` | POS | Cart badge is not displayed and count is 0 |
| TC-INV-010 | `test_add_single_product_to_cart` | POS | Badge shows 1 and the product button changes to Remove |
| TC-INV-011 | `test_add_multiple_products_to_cart` | POS | Badge shows 3 and all three buttons change to Remove |
| TC-INV-012 | `test_remove_product_from_inventory` | POS | Badge returns to 1; removed product shows Add to cart, remaining shows Remove |
| TC-INV-013 | `test_inventory_ui_elements` | UI | Title "Products"; four expected sort options; cart link and menu button visible |
| TC-INV-014 | `test_product_data_integrity` | DAT | 6 unique product names, all prices above 0, all descriptions non-empty |
| TC-INV-015 | `test_add_all_products_to_cart` | BND | Adding all 6 products shows badge 6 and all buttons become Remove |

## Shopping Cart (8)

| ID | Test | Type | Expected result |
|---|---|---|---|
| TC-CRT-001 | `test_open_empty_shopping_cart` | POS | Cart page opens with 0 items and no badge |
| TC-CRT-002 | `test_selected_products_are_shown_in_cart` | POS | Selected products appear with correct names, prices, quantity 1, and badge 2 |
| TC-CRT-003 | `test_remove_product_from_cart` | POS | Removing one of two products leaves the other and badge 1 |
| TC-CRT-004 | `test_remove_all_products_from_cart` | POS | Removing all products leaves 0 items and no badge |
| TC-CRT-005 | `test_continue_shopping_returns_to_inventory` | POS | Returns to inventory with 6 products and badge preserved (1) |
| TC-CRT-006 | `test_proceed_to_checkout` | POS | Checkout button navigates to checkout-step-one.html |
| TC-CRT-007 | `test_cart_ui_elements` | UI | Labels QTY and Description; Continue Shopping and Checkout buttons visible |
| TC-CRT-008 | `test_badge_disappears_when_last_item_is_removed` | BND | Removing the only item clears the cart and hides the badge |

## Checkout Information (10)

| ID | Test | Type | Expected result |
|---|---|---|---|
| TC-CHK-001 | `test_checkout_page_loads` | POS | Checkout step one loads with title and the three input fields |
| TC-CHK-002 | `test_valid_customer_information_continues_to_overview` | POS | Valid data navigates to checkout-step-two.html with title "Checkout: Overview" |
| TC-CHK-003 | `test_checkout_requires_customer_information[empty-first-name]` | NEG | Error "Error: First Name is required"; stays on step one |
| TC-CHK-004 | `test_checkout_requires_customer_information[empty-last-name]` | NEG | Error "Error: Last Name is required"; stays on step one |
| TC-CHK-005 | `test_checkout_requires_customer_information[empty-postal-code]` | NEG | Error "Error: Postal Code is required"; stays on step one |
| TC-CHK-006 | `test_checkout_requires_customer_information[all-fields-empty]` | NEG | First Name error is shown first; stays on step one |
| TC-CHK-007 | `test_cancel_returns_to_cart` | POS | Cancel returns to cart with both selected products |
| TC-CHK-008 | `test_checkout_overview_shows_selected_products` | POS | Overview lists both products with correct prices and quantity 1 |
| TC-CHK-009 | `test_overview_cancel_returns_to_inventory` | POS | Overview cancel returns to inventory with 6 products |
| TC-CHK-010 | `test_checkout_accepts_alphanumeric_postal_code` | DAT | Postal code "ABCDE" is accepted and overview loads |

## Checkout Overview / Order (7)

| ID | Test | Type | Expected result |
|---|---|---|---|
| TC-ORD-001 | `test_overview_lists_selected_products` | POS | Overview lists the 3 products with correct prices and quantity 1 |
| TC-ORD-002 | `test_item_subtotal_matches_product_prices` | DAT | Item subtotal equals 47.97 and the sum of product prices |
| TC-ORD-003 | `test_tax_is_eight_percent_of_subtotal` | DAT | Tax equals 8% of the subtotal (3.84) within 0.01 |
| TC-ORD-004 | `test_total_equals_subtotal_plus_tax` | DAT | Total equals 51.81 and subtotal plus tax within 0.01 |
| TC-ORD-005 | `test_finish_order_shows_confirmation` | POS | Finish navigates to checkout-complete.html with title and thank-you header |
| TC-ORD-006 | `test_order_confirmation_message` | POS | Confirmation text matches the expected dispatch message exactly |
| TC-ORD-007 | `test_back_home_returns_to_inventory` | POS | Back Home returns to inventory with 6 products and a cleared cart |

## Logout (4)

| ID | Test | Type | Expected result |
|---|---|---|---|
| TC-OUT-001 | `test_logout_returns_to_login_page` | POS | Logout returns to the login page; inventory is no longer available |
| TC-OUT-002 | `test_menu_shows_expected_links` | UI | Menu shows All Items, Reset App State, and Logout links |
| TC-OUT-003 | `test_logged_out_user_cannot_access_inventory` | NEG | Direct inventory access shows the session error message |
| TC-OUT-004 | `test_login_again_after_logout` | POS | Logging in again returns to inventory with 6 products |

## End-to-end Regression (2)

| ID | Test | Type | Expected result |
|---|---|---|---|
| TC-REG-001 | `test_full_purchase_flow` | E2E | Login, add 3 products, verify cart, checkout, verify total 51.81, finish order, verify header, return home with cleared cart |
| TC-REG-002 | `test_login_logout_login_flow` | E2E | Login, logout, login again; inventory loads with 6 products and no badge |

**Total: 63 test cases** (all passed on the final execution).
