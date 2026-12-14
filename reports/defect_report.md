# SauceDemo Defect Report

- Date of execution: 15 December 2026
- Application under test: https://www.saucedemo.com/
- Browser: Google Chrome 158.0.8127.108 (Windows 11)
- Automation stack: Python 3.15.2, Selenium 4.54.0, Pytest 9.2.0, pytest-html 4.2.0
- Evidence collected by: `tools/defect_exploration.py`, `tools/verify_visual_user_prices.py`
- Raw data: `reports/defect_exploration.json`, `reports/visual_user_price_check.txt`
- Screenshots: `screenshots/defects/`

These defects were reproduced against the live application with the special SauceDemo
test accounts. They are genuine application behavior, not automation errors.

## Severity definitions

| Level | Meaning |
|---|---|
| Critical | Blocks a core purchase flow or corrupts business data |
| High | Major function is broken, but a workaround exists |
| Medium | Wrong content or display, but the flow still works |
| Low | Cosmetic or minor usability issue |

## Summary

| ID | Account | Module | Defect | Severity | Status |
|---|---|---|---|---|---|
| DEF-001 | problem_user | Product Inventory | All 6 product images are the same 404 placeholder image | Medium | Open |
| DEF-002 | problem_user | Product Inventory | Sorting does not change the product order | High | Open |
| DEF-003 | problem_user | Shopping Cart | "Add to cart" does nothing for all 6 products | Critical | Open |
| DEF-004 | error_user | Shopping Cart | "Add to cart" fails for 4 of 6 products | Critical | Open |
| DEF-005 | error_user | Shopping Cart | "Remove" does not remove an item from the cart | High | Open |
| DEF-006 | error_user | Checkout | Checkout button does not navigate to customer information | Critical | Open |
| DEF-007 | visual_user | Product Inventory | Product prices change on every page load | Critical | Open |
| DEF-008 | visual_user | Product Inventory | Sauce Labs Backpack shows the 404 placeholder image | Medium | Open |
| DEF-009 | visual_user | Product Inventory | Cart icon/badge misaligned and product image oversized | Medium | Open |

## Detailed findings

### DEF-001 — problem_user: duplicate 404 product images

- **Steps:** Log in as `problem_user`. Open the product inventory.
- **Expected:** Six product-specific images (as `standard_user` shows six unique images).
- **Actual:** All six images use `sl-404-Cq1a9k9X.jpg` (unique image count = 1 of 6).
- **Evidence:** `screenshots/defects/problem_user_inventory.png`,
  `reports/defect_exploration.json` (`problem_user.unique_image_srcs = 1`).

### DEF-002 — problem_user: sorting has no effect

- **Steps:** Log in as `problem_user`. Select "Price (low to high)".
- **Expected:** Products reorder from the lowest price to the highest price.
- **Actual:** The order is unchanged:
  Backpack, Bike Light, Bolt T-Shirt, Fleece Jacket, Onesie, Test.allTheThings() T-Shirt.
- **Evidence:** `reports/defect_exploration.json`
  (`problem_user.sort.sort_changed = false`).

### DEF-003 — problem_user: add to cart is non-functional

- **Steps:** Log in as `problem_user`. Click "Add to cart" on each of the six products.
- **Expected:** Each button changes to "Remove" and the cart badge counts the items.
- **Actual:** All buttons remain "Add to cart" and the cart badge stays at 0 for all six
  products. The purchase flow cannot be started for this account.
- **Evidence:** `reports/defect_exploration.json`
  (`problem_user.cart.add_results`, `problem_user.cart.badge = "0"`).

### DEF-004 — error_user: add to cart fails for four products

- **Steps:** Log in as `error_user`. Click "Add to cart" on all six products.
- **Expected:** All six products are added (badge = 6).
- **Actual:** Only Sauce Labs Backpack and Sauce Labs Bike Light are added (badge = 2).
  Bolt T-Shirt, Fleece Jacket, Onesie, and Test.allTheThings() T-Shirt stay as
  "Add to cart".
- **Evidence:** `reports/defect_exploration.json`
  (`error_user.cart.add_results`, `badge = "2"`),
  `screenshots/defects/error_user_inventory.png`.

### DEF-005 — error_user: cart item cannot be removed

- **Steps:** Log in as `error_user`. Add Backpack and Bike Light. Open the cart and
  click "Remove" on the first item.
- **Expected:** The cart shows 1 remaining item.
- **Actual:** The cart still shows 2 items (`remove_result = "not removed"`).
- **Evidence:** `reports/defect_exploration.json`
  (`error_user.checkout.items_before = 2`, `items_after = 2`).

### DEF-006 — error_user: checkout button is blocked

- **Steps:** Log in as `error_user`. Add the two products that can be added. Open the
  cart, then click "Checkout".
- **Expected:** The "Checkout: Your Information" page opens
  (`checkout-step-one.html`).
- **Actual:** The browser stays on `cart.html`; no error message is displayed. The
  order cannot be completed for this account.
- **Evidence:** `reports/defect_exploration.json`
  (`error_user.checkout.checkout = "did not reach checkout step one"`),
  `screenshots/defects/error_user_checkout_blocked.png`.

### DEF-007 — visual_user: prices change on every page load

- **Steps:** Log in as `visual_user`. Read the six prices, refresh the inventory page,
  and read them again (three loads in one session).
- **Expected:** Prices stay at the catalog values used by `standard_user`
  ($29.99, $9.99, $15.99, $49.99, $7.99, $15.99).
- **Actual:** Every load produces different prices. Observed across three loads:

  | Product | Load 1 | Load 2 | Load 3 |
  |---|---|---|---|
  | Sauce Labs Backpack | $8.74 | $23.92 | $37.92 |
  | Sauce Labs Bike Light | $80.89 | $27.31 | $33.59 |
  | Sauce Labs Bolt T-Shirt | $62.62 | $85.29 | $73.04 |
  | Sauce Labs Fleece Jacket | $19.92 | $38.58 | $75.18 |
  | Sauce Labs Onesie | $86.03 | $68.24 | $18.40 |
  | Test.allTheThings() T-Shirt (Red) | $8.39 | $46.28 | $7.71 |

  A previous three-load check produced different values again, and an earlier
  session showed Backpack at $20.95 and $96.46. This is a critical data-integrity
  defect because order totals can never be trusted for this account.
- **Evidence:** `reports/visual_user_price_check.txt`,
  `screenshots/defects/visual_user_inventory.png`.

### DEF-008 — visual_user: wrong product image

- **Steps:** Log in as `visual_user` and inspect the Sauce Labs Backpack image.
- **Expected:** The backpack image (`sauce-backpack-1200x1500-CjRW-Djj.jpg`).
- **Actual:** The `sl-404-Cq1a9k9X.jpg` placeholder (dog photo) is displayed for the
  Backpack, while the other five images are correct.
- **Evidence:** `screenshots/defects/visual_user_inventory.png`,
  `reports/defect_exploration.json` (`visual_user` image source).

### DEF-009 — visual_user: misaligned header and oversized image

- **Steps:** Log in as `visual_user`, add one product, and compare the layout with
  `standard_user`.
- **Expected (standard_user baseline):** cart icon at x=1460.8, y=10;
  badge at x=1480.8, y=10; product image displayed at 158.9 x 238.4 px.
- **Actual (visual_user):** cart icon at x=1274.8, y=39.0; badge at x=1295.8, y=40.0;
  product image displayed at 262.0 x 238.4 px. The cart icon and badge are shifted
  down and left, and the product image is about 65% wider than the baseline.
- **Evidence:** `screenshots/defects/standard_user_inventory.png`,
  `screenshots/defects/visual_user_inventory.png`,
  `reports/defect_exploration.json` (`layout` objects).

## Behavior that is not a defect

| Observation | Explanation |
|---|---|
| `locked_out_user` cannot log in and shows "Epic sadface: Sorry, this user has been locked out." | Intentional SauceDemo test account behavior; validated by `test_login_with_locked_out_user` |
| `performance_glitch_user` takes about 5.73 s to reach inventory versus 0.62 s for `standard_user` | Intentional latency simulation. Registered in `reports/defect_exploration.json`. The framework uses explicit waits up to 20 s, so this is handled without `time.sleep()` |
| `problem_user` can still log in successfully | Login is not broken for this account; the defects appear after login |

## Automation errors (framework issues), not application defects

| ID | What happened | Root cause | Resolution |
|---|---|---|---|
| AE-001 | During Phase 4, one test aborted at browser startup with `SessionNotCreatedException: chrome not reachable` | Chrome session/resource contention from rapid sequential launches, not the website | `conftest.py` now gives every session an isolated temporary Chrome profile and cleans it up; the suite then passed 16/16 |
| AE-002 | `test_login_page_ui_elements` failed once because the Login button text was read as an empty string | Automation bug: the Login button is an `<input type="submit">`, so Selenium `.text` is empty; the label is in the `value` attribute | `LoginPage.get_login_button_text()` now reads `value` first. Screenshot evidence: `screenshots/framework_issues/tests_test_login.py_test_login_page_ui_elements_20261215_004915.png`; it also proves screenshot-on-failure works |
| AE-003 | During the first full Phase 5 run, 10 tests failed and 17 errored with timeouts on cart, checkout, and logout clicks, while inventory and login tests passed | Automation timing race: a single click was sent before the React app finished attaching handlers, so the click had no effect. Only inventory actions had retry logic | Added `BasePage.click_until()` — it retries the click with explicit waits until the expected effect (URL change, element state, or cart count) is observed — and applied it to every page object. The 31 affected tests then passed 31/31. Screenshots: `screenshots/framework_issues/` |

## How to reproduce the evidence

```powershell
.venv\Scripts\python.exe tools\defect_exploration.py
.venv\Scripts\python.exe tools\verify_visual_user_prices.py
```

Both scripts open Chrome, use the public SauceDemo accounts, and write the evidence
files listed above. They are diagnostic tools and are not part of the pytest suite.

## Conclusion

Nine reproducible application defects were found across the intentionally impaired
accounts: four critical defects (`problem_user` add-to-cart failure, `error_user`
add-to-cart failure for four products, `error_user` blocked checkout, and
`visual_user` price instability), two High, and three Medium. The standard account
used for the main regression suite behaves correctly. Framework-side problems were
separated from application defects and fixed within the automation code.
