# Presentation Outline - SauceDemo Automation Project

Draft structure for a 10-15 minute presentation (about 12 slides). Adjust the number of slides and timing to the course requirements.

## Slide 1 - Title

- SauceDemo UI Test Automation
- IT-TESTQUA31 Final Project
- Your name, date
- Stack line: Python, Selenium WebDriver, pytest, Page Object Model

## Slide 2 - Project objective and scope

- Automate the six main modules of SauceDemo: login, inventory, cart, checkout, order, logout
- Deliver a maintainable framework, not just a set of scripts
- Produce real defect evidence and reporting
- Out of scope: performance, security, API, mobile

## Slide 3 - Application and test accounts

- SauceDemo is a public demo shop with intentionally impaired accounts
- `standard_user` used for deterministic pass/fail checks
- `problem_user`, `error_user`, `visual_user` explored for defects
- `locked_out_user` used for a negative test
- `performance_glitch_user` noted as intentionally slow, not a defect

## Slide 4 - Architecture

- Page Object Model: LoginPage, InventoryPage, CartPage, CheckoutPage, OverviewPage + BasePage
- `conftest.py`: fresh browser per test, temporary Chrome profile, screenshot-on-failure hook
- `pytest.ini`: markers and self-contained HTML report
- `config/config.py`: base URL, explicit wait, page-load timeout
- Diagram suggestion: test -> page object -> Selenium -> Chrome

## Slide 5 - Test coverage

| Module | Tests |
|---|---|
| Smoke | 1 |
| Login | 16 |
| Inventory | 15 |
| Cart | 8 |
| Checkout info | 10 |
| Overview/order | 7 |
| Logout | 4 |
| Regression | 2 |
| **Total** | **63** |

- 63 tests, requirement was at least 50
- Positive, negative, boundary, UI, data validation, E2E

## Slide 6 - Test design techniques

- Parametrization examples: 5 valid accounts, 2 invalid usernames, 2 invalid passwords, 3 empty-credential combinations, 4 checkout field combinations, 4 sort modes
- Data-driven expected product data (names, prices, descriptions)
- Arithmetic validation: subtotal 47.97, tax 8% = 3.84, total 51.81
- Session validation: direct inventory access after logout

## Slide 7 - Reliability engineering

- Explicit waits only; no `time.sleep()`
- `click_until()`: retry a click until the expected effect appears (URL change, element state, cart count)
- Why: React hydration can swallow the first click after navigation
- Isolated temporary Chrome profiles avoid startup contention
- Screenshot + URL captured on failure and embedded in the HTML report

## Slide 8 - Execution results

- Final run: 63 passed, 0 failed, 0 skipped; 100% pass rate; 4 min 54 s
- Command: `pytest --html=reports/test_report.html --self-contained-html`
- Report includes durations, markers, metadata
- Mention: first full run exposed automation timing issue; fixed; then 63/63 twice

## Slide 9 - Defects found

- 9 reproducible application defects: 4 Critical, 2 High, 3 Medium
- Critical highlights:
  - problem_user: Add to cart does nothing
  - error_user: Add to cart fails for 4 of 6 products
  - error_user: Checkout blocked
  - visual_user: Prices change on every load (data integrity)
- Other: duplicate 404 images, sorting no-op, remove no-op, misalignment
- Separate automation errors AE-001 to AE-003

## Slide 10 - Evidence and reporting

- `reports/test_report.html` (self-contained, embeds failure screenshot and URL)
- `reports/defect_report.md` with steps to reproduce and evidence
- `screenshots/defects/` (visual proof)
- `reports/defect_exploration.json`, `reports/visual_user_price_check.txt`
- Framework issues documented in `screenshots/framework_issues/`

## Slide 11 - Challenges and lessons learned

- Flaky-looking failures were automation timing, not app bugs: evidence-first diagnosis
- Distinguishing product defects from script defects keeps the report credible
- Explicit waits plus effect-based retries are more reliable than sleeps
- Stable test data and fresh sessions are essential for repeatability
- Value of screenshots embedded in reports

## Slide 12 - Conclusion and Q&A

- 63 automated tests, all six modules, 100% pass on final run
- Real defects found and documented with evidence
- Maintainable POM framework ready to extend
- Questions

## Optional demo script (2-3 minutes)

1. Run one module: `.venv\Scripts\python.exe -m pytest tests/test_cart.py -v`
2. Open `reports/test_report.html` and show the result table
3. Show `reports/defect_report.md` critical defects
4. Run `tools\verify_visual_user_prices.py` and show changing prices
5. Explain `click_until()` briefly in `pages/base_page.py`

## Presentation tips

- Show real artifacts, not claims: report, screenshots, defect evidence
- Be ready to explain why the pass rate is 100% while defects exist (different accounts and purpose)
- Keep the demo pre-run in case of network problems; keep screenshots of results
- Rehearse the demo commands before the defense
