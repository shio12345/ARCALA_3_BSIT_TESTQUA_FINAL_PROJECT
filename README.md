# SauceDemo Automation Project

UI test automation framework for [SauceDemo](https://www.saucedemo.com/), built with Python, Selenium WebDriver, and pytest using the Page Object Model (POM) design pattern. Final project for the IT-TESTQUA31 course.

## Highlights

- **63 automated tests** covering all six major application modules
- **100% pass rate** on the final full execution (63/63, 0 failed, 0 skipped)
- Page Object Model with dedicated page objects and a shared `BasePage`
- Explicit waits only - no `time.sleep()` used for waiting
- Configurable `ACTION_DELAY` (default 2s, demo-only) to slow down browser actions for presentations; set to 0 for normal runs
- Effect-based click retries (`click_until`) to avoid SPA hydration races
- Automatic screenshot capture on failure, embedded directly into a self-contained HTML report
- **9 application defects** documented with reproducible evidence
- Framework defects separated from application defects (AE-001 to AE-003)

## Tech stack

| Tool | Version |
|---|---|
| Python | 3.15.2 |
| Selenium WebDriver | 4.54.0 |
| pytest | 9.2.0 |
| pytest-html | 4.2.0 |
| pytest-metadata | 3.1.1 |
| Google Chrome | 158.0.8127.108 |
| OS | Windows 11 |

## Project structure

```
SauceDemo_Automation_Project/
├── config/
│   └── config.py                 # BASE_URL, timeouts, headless flag, ACTION_DELAY
├── pages/
│   ├── base_page.py              # shared waits, click_until, helpers
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   ├── checkout_page.py
│   └── overview_page.py
├── tests/
│   ├── test_smoke.py             # 1 test
│   ├── test_login.py             # 16 tests
│   ├── test_inventory.py         # 15 tests
│   ├── test_cart.py              # 8 tests
│   ├── test_checkout.py          # 10 tests
│   ├── test_order.py             # 7 tests
│   ├── test_logout.py            # 4 tests
│   └── test_regression.py        # 2 tests
├── tools/
│   ├── defect_exploration.py     # explores intentionally impaired accounts
│   └── verify_visual_user_prices.py
├── reports/
│   ├── test_report.html          # generated HTML report
│   ├── defect_report.md          # 9 defects + automation errors
│   ├── defect_exploration.json
│   └── visual_user_price_check.txt
├── screenshots/
│   ├── defects/                  # evidence of application defects
│   └── framework_issues/         # evidence of automation issues
├── conftest.py                   # driver fixture + screenshot-on-failure hook
├── pytest.ini                    # report options + markers
├── requirements.txt
└── README.md
```

## Prerequisites

- Windows with Google Chrome installed
- Python 3.11+ (tested on 3.15.2)
- Internet access to https://www.saucedemo.com/

## Setup

```powershell
cd C:\Users\shyriel\OneDrive\Desktop\Python\SauceDemo_Automation_Project
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Selenium Manager downloads the matching ChromeDriver automatically.

## Running tests

Run the full suite and generate the self-contained HTML report:

```powershell
.venv\Scripts\python.exe -m pytest --html=reports/test_report.html --self-contained-html
```

Run by marker (from `pytest.ini`):

```powershell
.venv\Scripts\python.exe -m pytest -m smoke -v
.venv\Scripts\python.exe -m pytest -m regression -v
.venv\Scripts\python.exe -m pytest -m "ui or boundary or data" -v
```

Run a single module:

```powershell
.venv\Scripts\python.exe -m pytest tests/test_cart.py -v
```

Run the defect exploration scripts (write evidence to `reports/` and `screenshots/defects/`):

```powershell
.venv\Scripts\python.exe tools\defect_exploration.py
.venv\Scripts\python.exe tools\verify_visual_user_prices.py
```

## Test coverage

| Module | File | Tests | Coverage focus |
|---|---|---|---|
| Smoke | `test_smoke.py` | 1 | Site reachable, login form displayed |
| Login and Authentication | `test_login.py` | 16 | Valid/invalid/empty credentials, locked-out account, UI, boundary inputs, all test accounts |
| Product Inventory | `test_inventory.py` | 15 | Product content, four sort modes, add/remove, badge, UI, data integrity, all 6 products |
| Shopping Cart | `test_cart.py` | 8 | Empty cart, contents, remove one/all, continue shopping, checkout navigation, UI, badge removal |
| Checkout Information | `test_checkout.py` | 10 | Page load, valid/empty fields, cancel, overview contents, alphanumeric postal code |
| Checkout Overview | `test_order.py` | 7 | Product list, subtotal, 8% tax, total, finish, confirmation, back home |
| Order Completion and Logout | `test_logout.py` | 4 | Logout, menu links, session protection, login again |
| Regression | `test_regression.py` | 2 | Full purchase flow, login-logout-login flow |
| **Total** | | **63** | |

Test types include positive, negative, boundary, UI, data validation, smoke, and end-to-end regression tests.

## Reports and evidence

- `reports/test_report.html` - self-contained HTML report with per-test durations, markers, captured URL and embedded screenshot on failure.
- `reports/defect_report.md` - 9 reproducible application defects (4 Critical, 2 High, 3 Medium) with evidence references, plus 3 automation errors kept separately.
- `screenshots/defects/` - visual evidence for application defects.
- `screenshots/framework_issues/` - evidence for automation issues fixed during development (includes proof that screenshot-on-failure works).
- Failure screenshots from a test run are saved to `screenshots/` automatically and also embedded in the HTML report.

## Defect summary

| ID | Account | Defect | Severity |
|---|---|---|---|
| DEF-001 | problem_user | All product images replaced by the same `sl-404` placeholder | Medium |
| DEF-002 | problem_user | Sorting dropdown has no effect | High |
| DEF-003 | problem_user | Add to cart does nothing for all products | Critical |
| DEF-004 | error_user | Add to cart fails for 4 of 6 products | Critical |
| DEF-005 | error_user | Remove from cart does nothing | High |
| DEF-006 | error_user | Checkout button does not navigate | Critical |
| DEF-007 | visual_user | Prices change on every page load | Critical |
| DEF-008 | visual_user | Backpack image is the 404 placeholder | Medium |
| DEF-009 | visual_user | Cart badge misaligned and image oversized | Medium |

Full details, steps to reproduce, and evidence: `reports/defect_report.md`.

## Robustness notes

- `BasePage.pause()` applies `Config.ACTION_DELAY` seconds after important actions (username, password, login, add/remove cart, checkout, checkout info, order completion, logout) so demonstrations are easy to follow. It is a presentation aid only and never used for synchronization; set `ACTION_DELAY = 0` (or `1`/`3`) in `config/config.py` to adjust or disable it.
- `BasePage.click_until()` retries a click until the expected effect is observed (URL change, element state, cart count). This fixed lost first clicks caused by React hydration timing.
- Each session uses an isolated temporary Chrome profile, which avoids Chrome startup contention on Windows.
- Page load and element waits are explicit and configurable in `config/config.py`.
- The impaired test accounts are used intentionally: deterministic pass/fail assertions run on `standard_user`, while `problem_user`, `error_user`, and `visual_user` are explored by the defect scripts.

## Limitations

- Chrome only; no cross-browser matrix.
- No CI/CD integration or parallel execution.
- Tests depend on the public SauceDemo site and network availability.
