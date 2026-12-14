# Test Plan - SauceDemo UI Automation

| Field | Value |
|---|---|
| Course | IT-TESTQUA31 |
| Application under test | https://www.saucedemo.com/ |
| Document version | 1.0 |
| Date | 15 December 2026 |
| Automation stack | Python 3.15.2, Selenium WebDriver 4.54.0, pytest 9.2.0, pytest-html 4.2.0 |

## 1. Introduction

This document defines the test strategy for the automated UI testing of SauceDemo, a web shop demo application. The goal is to verify the six major application modules with a maintainable Page Object Model (POM) framework and to document any defects found in the intentionally impaired test accounts.

## 2. Objectives

- Verify the main business flows: login, product browsing, cart, checkout, order completion, and logout.
- Confirm expected validation behavior for invalid, empty, and boundary inputs.
- Validate calculated values (subtotal, 8% tax, total).
- Provide repeatable, independent automated tests with clear failure diagnostics.
- Produce evidence of application defects without confusing them with automation errors.

## 3. Scope

### In scope

1. Login and authentication (including locked-out user and all provided test accounts)
2. Product inventory and sorting
3. Shopping cart operations
4. Checkout information entry and validation
5. Checkout overview and price calculations
6. Order completion and logout/session behavior

### Out of scope

- Performance, load, and stress testing
- Security and penetration testing
- API testing
- Mobile and cross-browser testing (Chrome is the only supported browser)
- Visual regression testing tools
- Testing of the intentionally impaired accounts as pass/fail assertions (they are explored separately for defect evidence)

## 4. Test approach

- **Design pattern**: Page Object Model. Each page has its own class; shared waits and helpers live in `BasePage`.
- **Test runner**: pytest with parametrization for data-driven cases (`pytest.mark.parametrize`).
- **Synchronization**: explicit waits only (`WebDriverWait` + expected conditions). No fixed `time.sleep()`.
- **Robust clicking**: `BasePage.click_until()` retries a click until an observable effect occurs (URL change, element state, or cart count) to eliminate React hydration timing races.
- **Isolation**: each test receives a fresh browser session using a temporary Chrome profile.
- **Diagnostics**: on failure, a screenshot and the current URL are captured and embedded into the self-contained HTML report.
- **Defect exploration**: dedicated scripts (`tools/defect_exploration.py`, `tools/verify_visual_user_prices.py`) collect reproducible evidence from `problem_user`, `error_user`, and `visual_user`.

## 5. Test environment

| Component | Value |
|---|---|
| Operating system | Windows 11 |
| Python | 3.15.2 (virtual environment `.venv`) |
| Selenium WebDriver | 4.54.0 (Selenium Manager resolves ChromeDriver) |
| pytest | 9.2.0 |
| pytest-html | 4.2.0 |
| Browser | Google Chrome 158.0.8127.108 |
| Network | Public internet access required |

## 6. Test data

| Account | Password | Purpose |
|---|---|---|
| standard_user | secret_sauce | Primary account for deterministic pass/fail tests |
| problem_user | secret_sauce | Login test only; defects explored separately |
| performance_glitch_user | secret_sauce | Login test only; slow behavior noted, not a defect |
| error_user | secret_sauce | Login test only; defects explored separately |
| visual_user | secret_sauce | Login test only; defects explored separately |
| locked_out_user | secret_sauce | Negative login test |
| invalid / empty / boundary values | n/a | Negative and boundary login tests |

Checkout customer data used: Juan / Dela Cruz / 1000; alphanumeric postal variant: ABCDE.

## 7. Test coverage

| Module | Automated tests |
|---|---|
| Smoke | 1 |
| Login and Authentication | 16 |
| Product Inventory | 15 |
| Shopping Cart | 8 |
| Checkout Information | 10 |
| Checkout Overview | 7 |
| Order Completion and Logout | 4 |
| End-to-end Regression | 2 |
| **Total** | **63** |

Test types: positive, negative, boundary, UI, data validation, smoke, and end-to-end regression. Full case list: `docs/test_cases.md`.

## 8. Entry and exit criteria

### Entry criteria

- Chrome installed and internet access available.
- Python dependencies installed from `requirements.txt`.
- SauceDemo reachable.

### Exit criteria

- All automated tests execute without collection errors.
- All deterministic tests pass (defects on impaired accounts are documented, not asserted).
- HTML report generated with pass/fail details and diagnostics.
- Defect report completed with evidence.

## 9. Execution results

| Date | Scope | Executed | Passed | Failed | Pass rate | Duration |
|---|---|---|---|---|---|---|
| 15 Dec 2026 | Full suite (63 tests) | 63 | 63 | 0 | 100% | 294.93 s (4:54) |

Command:

```powershell
.venv\Scripts\python.exe -m pytest --html=reports/test_report.html --self-contained-html
```

Report: `reports/test_report.html`. During development, the first full run exposed an automation timing issue (lost clicks during page hydration), fixed with `click_until()`. The affected 31 tests then passed 31/31 and the complete suite passed twice. Details: AE-003 in `reports/defect_report.md`.

## 10. Defect management

- Severity levels: Critical (core flow blocked), High (major function incorrect), Medium (degraded usability/data), Low (cosmetic).
- 9 application defects documented: 4 Critical, 2 High, 3 Medium.
- 3 automation errors documented separately and fixed in the framework.
- Full details, reproduction steps, and evidence: `reports/defect_report.md`.

## 11. Risks and mitigations

| Risk | Mitigation |
|---|---|
| React hydration causes lost first clicks | Effect-based `click_until()` retries with explicit waits |
| Chrome startup contention on Windows | Isolated temporary user profile per session |
| External site changed or unavailable | Tests fail with screenshot and URL evidence for triage |
| `performance_glitch_user` intentionally slow | Not asserted as a defect; login assertion uses generous waits |
| `visual_user` prices randomize per load | Excluded from deterministic assertions; documented as DEF-007 |
| Flaky-looking failures | Screenshots + URL + HTML report aid root-cause analysis; automation errors distinguished from defects |

## 12. Deliverables

- Automated test suite: `tests/` (63 tests)
- Page objects: `pages/`
- Shared fixtures and failure hook: `conftest.py`
- HTML test report: `reports/test_report.html`
- Defect report: `reports/defect_report.md`
- Evidence: `screenshots/defects/`, `reports/defect_exploration.json`, `reports/visual_user_price_check.txt`
- Test plan, test cases, and defense materials: `docs/`
