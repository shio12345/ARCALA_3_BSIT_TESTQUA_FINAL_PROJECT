# Defense Preparation - Likely Questions and Answers

## 1. Why did you use the Page Object Model?

Each page is represented by a class that owns its locators and actions. Tests describe user behavior, not DOM details. When the UI changes, only the page object changes, and all tests reuse the same locators and wait logic. `BasePage` centralizes waits and the `click_until()` helper.

## 2. Why pytest and not unittest?

pytest provides concise assertions, fixtures, parametrization, markers, and a rich plugin ecosystem. `pytest-html` generates the report, and markers let me run subsets such as `-m regression` or `-m "ui or boundary"` without changing code.

## 3. Why explicit waits instead of `time.sleep()`?

Sleeps make tests slow and still flaky. Explicit waits poll until a condition is true and fail with a clear timeout otherwise. The only retry mechanism is `click_until()`, which re-clicks until an observable effect appears and uses explicit waits internally.

## 4. What is `click_until()` and why did you add it?

It retries a click until an expected effect is observed: URL change, element visibility/text, or cart count. During the first full run, several clicks after navigation were lost because the React app had not attached handlers yet. A single click silently did nothing, causing timeouts. `click_until()` fixed it: 31 affected tests passed, then the full suite passed twice.

## 5. How do you ensure tests are independent?

Each test gets a fresh `driver` fixture instance: a new Chrome session with a temporary user profile. Cookies and cart state do not leak between tests. The profile directory is removed in teardown, and the browser always quits.

## 6. Why is the pass rate 100% if you found 9 defects?

The pass/fail suite targets `standard_user` and asserts expected behavior, so it should pass. Defects live in intentionally impaired accounts (`problem_user`, `error_user`, `visual_user`). Asserting their broken behavior as failures would make the suite red for known reasons. Instead, the defect scripts reproduce and document them with evidence, separated from regression results.

## 7. How do you distinguish an application defect from an automation error?

I reproduce the behavior independently, check whether it also occurs with a known-good account, and examine the evidence (URL, screenshot, DOM). Framework problems are logged as AE items and fixed in the test code. For example, the Login button is an `<input type="submit">`, so Selenium `.text` is empty; that was AE-002, fixed by reading the `value` attribute. Lost clicks were AE-003, fixed with `click_until()`.

## 8. Which defects are the most severe and why?

The four Critical ones: `problem_user` add-to-cart does nothing, `error_user` add-to-cart fails for four products, `error_user` checkout is blocked, and `visual_user` prices change on every page load. The first three block the purchase flow; the last is a data-integrity issue that would mislead customers and corrupt order totals.

## 9. How did you validate prices, tax, and totals?

The order tests select three products worth 29.99 + 9.99 + 7.99 = 47.97. They assert the subtotal, assert tax equals 8% of the subtotal (3.84) within 0.01, and assert total equals subtotal plus tax (51.81) within 0.01. The end-to-end regression test asserts the same total.

## 10. What happens when a test fails?

The `pytest_runtest_makereport` hook runs after the call phase. It captures a PNG screenshot, saves it to `screenshots/`, embeds it in the HTML report as base64, and attaches the current URL. Teardown still quits the browser. The report then shows exactly where and on which page the failure occurred.

## 11. What is your coverage, and what is not covered?

63 tests across all six modules: login, inventory, cart, checkout information, overview/order, and logout, plus smoke and regression. Not covered: performance, security, API, mobile, cross-browser, and true visual regression. Chrome is the only browser tested.

## 12. How do you handle dynamic data and parametrization?

Pairs of values live in `pytest.mark.parametrize` lists: accounts, invalid inputs, checkout combinations, and sort modes. Each case gets a readable test ID such as `[empty-postal-code]` or `[price-low-to-high]`, which appears in the report.

## 13. Why separate defect exploration tools from the pytest suite?

The impaired accounts are intentionally unstable (random prices, missing images, broken buttons). Putting them as failing assertions would make every run red and hide real regressions. The exploratory scripts generate evidence on demand (`reports/defect_exploration.json`, `screenshots/defects/`), keeping the main suite deterministic.

## 14. How would you extend this framework or add CI?

Add page objects for new pages, reuse `BasePage` waits, add tests under `tests/`, and tag them with markers. For CI, install dependencies from `requirements.txt`, run headless (`Config.HEADLESS = True`), publish the HTML report as an artifact, and optionally shard tests per module.

## 15. What are the limitations of your solution?

Single browser, dependency on the public site and network, no parallel execution, no CI pipeline, and exploratory evidence is manually triggered. Timeouts also depend on machine performance, though explicit waits reduce this risk.

## 16. What would you improve with more time?

Cross-browser support (Firefox/Edge), parallel execution with pytest-xdist, CI/CD with report artifacts, visual comparison for the `visual_user` layout issues, API-level checks for price consistency, and richer failure diagnostics (console logs, network trace).
