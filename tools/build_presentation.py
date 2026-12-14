from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

OUTPUT = Path("docs/SauceDemo_Automation_Presentation.pptx")
FONT = "Segoe UI"
NAVY = RGBColor(0x0B, 0x1F, 0x3A)
LIME = RGBColor(0x8C, 0xD6, 0x4B)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT = RGBColor(0xE8, 0xED, 0xF3)
DARK = RGBColor(0x1F, 0x29, 0x37)
GRAY = RGBColor(0x5B, 0x67, 0x75)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


def style_run(run, size, color, bold=False):
    run.font.name = FONT
    run.font.size = Pt(size)
    run.font.color.rgb = color
    run.font.bold = bold


def add_rect(slide, left, top, width, height, color):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape


def add_header(slide, title):
    box = slide.shapes.add_textbox(Inches(0.6), Inches(0.3), Inches(12.1), Inches(0.9))
    paragraph = box.text_frame.paragraphs[0]
    style_run(paragraph.add_run(), 30, NAVY, bold=True)
    paragraph.runs[0].text = title
    add_rect(slide, 0.62, 1.22, 1.5, 0.06, LIME)


def add_footer(slide, number):
    add_rect(slide, 0.6, 7.0, 12.13, 0.012, LIGHT)
    left = slide.shapes.add_textbox(Inches(0.6), Inches(7.05), Inches(9), Inches(0.3))
    left_paragraph = left.text_frame.paragraphs[0]
    run = left_paragraph.add_run()
    run.text = "SauceDemo UI Automation  |  IT-TESTQUA31"
    style_run(run, 10, GRAY)

    right = slide.shapes.add_textbox(Inches(11.9), Inches(7.05), Inches(0.9), Inches(0.3))
    right_paragraph = right.text_frame.paragraphs[0]
    right_paragraph.alignment = PP_ALIGN.RIGHT
    number_run = right_paragraph.add_run()
    number_run.text = f"{number:02d}"
    style_run(number_run, 10, GRAY)


def add_bullets(slide, items):
    box = slide.shapes.add_textbox(Inches(0.75), Inches(1.55), Inches(11.9), Inches(5.2))
    frame = box.text_frame
    frame.word_wrap = True
    first = True
    for text, level in items:
        paragraph = frame.paragraphs[0] if first else frame.add_paragraph()
        first = False
        paragraph.level = level
        paragraph.space_after = Pt(10 if level == 0 else 5)
        run = paragraph.add_run()
        run.text = ("• " if level == 0 else "– ") + text
        style_run(run, 20 if level == 0 else 16, DARK if level == 0 else GRAY, bold=level == 0)


def add_content_slide(number, title, items, notes):
    slide = prs.slides.add_slide(BLANK)
    add_header(slide, title)
    add_bullets(slide, items)
    add_footer(slide, number)
    slide.notes_slide.notes_text_frame.text = notes
    return slide


def format_cell(cell, text, size, color, bold=False, fill=None, align=PP_ALIGN.LEFT):
    cell.text = text
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    if fill is not None:
        cell.fill.solid()
        cell.fill.fore_color.rgb = fill
    paragraph = cell.text_frame.paragraphs[0]
    paragraph.alignment = align
    for run in paragraph.runs:
        style_run(run, size, color, bold=bold)


def add_notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


title_slide = prs.slides.add_slide(BLANK)
add_rect(title_slide, 0, 0, 13.333, 7.5, NAVY)
add_rect(title_slide, 0.9, 2.05, 2.4, 0.08, LIME)
title_box = title_slide.shapes.add_textbox(Inches(0.9), Inches(2.3), Inches(11.6), Inches(1.2))
title_paragraph = title_box.text_frame.paragraphs[0]
title_run = title_paragraph.add_run()
title_run.text = "SauceDemo UI Test Automation"
style_run(title_run, 44, WHITE, bold=True)
subtitle_box = title_slide.shapes.add_textbox(Inches(0.9), Inches(3.55), Inches(11.6), Inches(0.6))
subtitle_paragraph = subtitle_box.text_frame.paragraphs[0]
subtitle_run = subtitle_paragraph.add_run()
subtitle_run.text = "IT-TESTQUA31 Final Project"
style_run(subtitle_run, 24, LIME, bold=True)
stack_box = title_slide.shapes.add_textbox(Inches(0.9), Inches(4.35), Inches(11.6), Inches(0.5))
stack_paragraph = stack_box.text_frame.paragraphs[0]
stack_run = stack_paragraph.add_run()
stack_run.text = "Python  ·  Selenium WebDriver  ·  pytest  ·  Page Object Model"
style_run(stack_run, 18, LIGHT)
author_box = title_slide.shapes.add_textbox(Inches(0.9), Inches(5.55), Inches(11.6), Inches(0.5))
author_paragraph = author_box.text_frame.paragraphs[0]
author_run = author_paragraph.add_run()
author_run.text = "Presented by Shyriel Arcala  ·  15 December 2026"
style_run(author_run, 16, GRAY)
add_notes(
    title_slide,
    "Good day. My project is an automated UI test framework for SauceDemo, "
    "built with Python, Selenium WebDriver, pytest, and the Page Object Model. "
    "In the next 10 to 15 minutes I will show the design, the results, the defects "
    "I found, and a short demo.",
)

add_content_slide(
    2,
    "Project Objective and Scope",
    [
        ("Automate the six main modules of SauceDemo", 0),
        ("Login, product inventory, cart, checkout, order completion, logout", 1),
        ("Deliver a maintainable framework, not one-off scripts", 0),
        ("Page Object Model, shared waits, reusable page actions", 1),
        ("Produce real defect evidence with screenshots and reports", 0),
        ("Out of scope: performance, security, API, mobile, cross-browser", 0),
    ],
    "The requirement was at least 50 automated tests across six modules. "
    "I focused on a maintainable design and on producing credible evidence, "
    "not only a green test run.",
)

add_content_slide(
    3,
    "Application and Test Accounts",
    [
        ("SauceDemo: public demo shop hosted by Sauce Labs", 0),
        ("standard_user - deterministic pass/fail suite", 0),
        ("problem_user, error_user, visual_user - defect exploration", 0),
        ("locked_out_user - negative login test", 0),
        ("performance_glitch_user - intentionally slow, not a defect", 0),
        ("All accounts use the public password: secret_sauce", 0),
    ],
    "SauceDemo provides intentionally impaired accounts. The standard account is "
    "used for reliable regression checks; the others are explored separately so "
    "known-broken behavior does not hide real regressions.",
)

add_content_slide(
    4,
    "Architecture",
    [
        ("Flow: pytest tests -> Page Objects -> Selenium -> Chrome", 0),
        ("pages/: LoginPage, InventoryPage, CartPage, CheckoutPage, OverviewPage", 0),
        ("BasePage: explicit waits, click_until(), shared helpers", 0),
        ("conftest.py: fresh browser per test, temporary Chrome profile, failure screenshot", 0),
        ("pytest.ini: markers and self-contained HTML report", 0),
        ("config/config.py: base URL, explicit wait, page-load timeout", 0),
    ],
    "Every page owns its locators and actions. BasePage centralizes waits and helpers. "
    "conftest creates a new browser per test and embeds a screenshot when a test fails.",
)

coverage_slide = prs.slides.add_slide(BLANK)
add_header(coverage_slide, "Test Coverage - 63 Automated Tests")
coverage_rows = [
    ("Smoke", "1"),
    ("Login and authentication", "16"),
    ("Product inventory", "15"),
    ("Shopping cart", "8"),
    ("Checkout information", "10"),
    ("Checkout overview", "7"),
    ("Order completion and logout", "4"),
    ("End-to-end regression", "2"),
    ("Total", "63"),
]
table = coverage_slide.shapes.add_table(
    len(coverage_rows) + 1, 2, Inches(1.6), Inches(1.6), Inches(10.1), Inches(4.5)
).table
table.columns[0].width = Inches(8.1)
table.columns[1].width = Inches(2.0)
format_cell(table.cell(0, 0), "Module", 15, WHITE, bold=True, fill=NAVY)
format_cell(table.cell(0, 1), "Tests", 15, WHITE, bold=True, fill=NAVY, align=PP_ALIGN.CENTER)
for row_index, (module, count) in enumerate(coverage_rows, start=1):
    is_total = module == "Total"
    fill = LIGHT if row_index % 2 else WHITE
    if is_total:
        fill = NAVY
    color = WHITE if is_total else DARK
    format_cell(table.cell(row_index, 0), module, 14, color, bold=is_total, fill=fill)
    format_cell(table.cell(row_index, 1), count, 14, color, bold=is_total, fill=fill, align=PP_ALIGN.CENTER)
note_box = coverage_slide.shapes.add_textbox(Inches(1.6), Inches(6.3), Inches(10.1), Inches(0.5))
note_run = note_box.text_frame.paragraphs[0].add_run()
note_run.text = "Requirement: ≥ 50 tests  ·  Positive, negative, boundary, UI, data validation, end-to-end"
style_run(note_run, 13, GRAY)
add_footer(coverage_slide, 5)
add_notes(
    coverage_slide,
    "63 tests cover all six modules plus smoke and regression. Types include positive, "
    "negative, boundary, UI, and data validation. Parametrization keeps data-driven cases readable.",
)

add_content_slide(
    6,
    "Test Design Techniques",
    [
        ("Parametrization: 5 valid accounts, 4 sort modes, 4 checkout field combinations", 0),
        ("Data-driven expectations: 6 products with exact names, prices, descriptions", 0),
        ("Arithmetic validation: subtotal 47.97, tax 8% = 3.84, total 51.81", 0),
        ("Session validation: direct inventory access after logout is rejected", 0),
        ("Boundary inputs: whitespace, 200-character credentials, empty fields", 0),
    ],
    "Expected values come from the application contract, not from reading the page and "
    "asserting the same value back. The money checks validate the subtotal, the 8 percent "
    "tax, and the total within a one-cent tolerance.",
)

add_content_slide(
    7,
    "Reliability Engineering",
    [
        ("Explicit waits only - no time.sleep()", 0),
        ("click_until(): retries a click until URL, element state, or cart count changes", 0),
        ("Fixed lost first clicks during React hydration (AE-003)", 0),
        ("Isolated temporary Chrome profile per test avoids startup contention (AE-001)", 0),
        ("Failure hook: screenshot and current URL embedded in the HTML report", 0),
    ],
    "The first full run exposed failures that looked like application bugs. Evidence showed "
    "clicks were lost before React attached handlers. click_until retries until the effect is "
    "visible, which made all 31 affected tests pass.",
)

add_content_slide(
    8,
    "Execution Results",
    [
        ("63 passed  ·  0 failed  ·  0 skipped", 0),
        ("100% pass rate in 4 minutes 54 seconds", 0),
        ("pytest --html=reports/test_report.html --self-contained-html", 0),
        ("Report includes durations, markers, and environment metadata", 0),
        ("First full run exposed automation timing issues; after the fix, 63/63 passed twice", 0),
    ],
    "This is the actual final result. I am transparent that the first full run was red because "
    "of automation timing, not because of product defects. The fix is part of the framework and "
    "the report is regenerated from the clean run.",
)

defects_slide = prs.slides.add_slide(BLANK)
add_header(defects_slide, "Defects Found - 9 Total")
defect_rows = [
    ("DEF-003", "problem_user", "Add to cart does nothing", "Critical"),
    ("DEF-004", "error_user", "Add to cart fails for 4 of 6 products", "Critical"),
    ("DEF-006", "error_user", "Checkout button does not navigate", "Critical"),
    ("DEF-007", "visual_user", "Prices change on every page load", "Critical"),
]
defect_table = defects_slide.shapes.add_table(5, 4, Inches(0.8), Inches(1.65), Inches(11.7), Inches(2.7)).table
defect_table.columns[0].width = Inches(1.4)
defect_table.columns[1].width = Inches(2.2)
defect_table.columns[2].width = Inches(6.4)
defect_table.columns[3].width = Inches(1.7)
headers = ["ID", "Account", "Defect", "Severity"]
for column_index, header in enumerate(headers):
    format_cell(defect_table.cell(0, column_index), header, 14, WHITE, bold=True, fill=NAVY)
for row_index, row in enumerate(defect_rows, start=1):
    fill = LIGHT if row_index % 2 else WHITE
    for column_index, value in enumerate(row):
        align = PP_ALIGN.CENTER if column_index in (0, 3) else PP_ALIGN.LEFT
        format_cell(defect_table.cell(row_index, column_index), value, 13, DARK, fill=fill, align=align)
extra_box = defects_slide.shapes.add_textbox(Inches(0.85), Inches(4.75), Inches(11.6), Inches(1.5))
frame = extra_box.text_frame
frame.word_wrap = True
first_paragraph = frame.paragraphs[0]
first_run = first_paragraph.add_run()
first_run.text = "Also found: 2 High (sorting no-op, cart remove no-op) and 3 Medium (duplicate 404 images, layout misalignment)"
style_run(first_run, 15, DARK)
second_paragraph = frame.add_paragraph()
second_run = second_paragraph.add_run()
second_run.text = "Full details and evidence: reports/defect_report.md"
style_run(second_run, 15, GRAY)
add_footer(defects_slide, 9)
add_notes(
    defects_slide,
    "Nine defects in total: 4 Critical, 2 High, 3 Medium. These four critical defects block "
    "the purchase flow or corrupt displayed prices. Each has reproduction steps and screenshot "
    "evidence in the defect report.",
)

add_content_slide(
    10,
    "Evidence and Reporting",
    [
        ("reports/test_report.html - self-contained, embeds failure screenshot and URL", 0),
        ("reports/defect_report.md - 9 defects with steps to reproduce", 0),
        ("screenshots/defects/ - visual proof for application defects", 0),
        ("reports/defect_exploration.json and visual_user_price_check.txt", 0),
        ("Automation errors AE-001 to AE-003 documented separately", 0),
    ],
    "Reports are generated artifacts, so the evidence is reproducible. The final report has no "
    "failure screenshots because all tests passed; the mechanism was verified during a real "
    "failure and the evidence is kept in screenshots/framework_issues.",
)

add_content_slide(
    11,
    "Challenges and Lessons Learned",
    [
        ("Lost clicks looked like application bugs; evidence showed automation timing", 0),
        ("Separating product defects from script defects keeps reports credible", 0),
        ("Effect-based retries are more reliable than fixed sleeps", 0),
        ("Fresh sessions and stable data are essential for repeatability", 0),
        ("Embedded screenshots make failure triage much faster", 0),
    ],
    "The most valuable lesson was to investigate before blaming the application. A screenshot "
    "plus the URL showed the page was intact and the click was lost. That distinction is now "
    "part of the documentation.",
)

closing_slide = prs.slides.add_slide(BLANK)
add_rect(closing_slide, 0, 0, 13.333, 7.5, NAVY)
add_rect(closing_slide, 0.9, 1.75, 2.4, 0.08, LIME)
closing_title_box = closing_slide.shapes.add_textbox(Inches(0.9), Inches(1.95), Inches(11.5), Inches(1.0))
closing_title_paragraph = closing_title_box.text_frame.paragraphs[0]
closing_title_run = closing_title_paragraph.add_run()
closing_title_run.text = "Conclusion and Q&A"
style_run(closing_title_run, 40, WHITE, bold=True)
closing_box = closing_slide.shapes.add_textbox(Inches(0.9), Inches(3.15), Inches(11.5), Inches(2.6))
closing_frame = closing_box.text_frame
closing_frame.word_wrap = True
closing_points = [
    "63 automated tests across all six modules",
    "100% pass rate on the final full execution",
    "9 real defects documented with evidence",
    "Maintainable Page Object Model framework ready to extend",
    "Demo: run a module, open the report, show defect evidence",
]
for index, point in enumerate(closing_points):
    paragraph = closing_frame.paragraphs[0] if index == 0 else closing_frame.add_paragraph()
    paragraph.space_after = Pt(10)
    run = paragraph.add_run()
    run.text = "• " + point
    style_run(run, 20, LIGHT)
closing_footer = closing_slide.shapes.add_textbox(Inches(0.9), Inches(6.55), Inches(11.5), Inches(0.4))
closing_footer_run = closing_footer.text_frame.paragraphs[0].add_run()
closing_footer_run.text = "Thank you  ·  Questions welcome"
style_run(closing_footer_run, 16, LIME, bold=True)
add_notes(
    closing_slide,
    "Demo commands: run pytest on test_cart.py, open reports/test_report.html, then show "
    "reports/defect_report.md and run tools/verify_visual_user_prices.py to demonstrate the "
    "price instability. End with the Q&A preparation document.",
)

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
prs.save(OUTPUT)
print(f"Saved {OUTPUT} with {len(prs.slides)} slides")
for index, slide in enumerate(prs.slides, start=1):
    for shape in slide.shapes:
        if shape.has_text_frame and shape.text_frame.text.strip():
            print(f"Slide {index}: {shape.text_frame.text.splitlines()[0][:70]}")
            break
