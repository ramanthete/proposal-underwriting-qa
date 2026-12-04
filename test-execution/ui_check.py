"""Runs the GUI test cases (TC_UI_xxx) in a real browser and records the results.
Usage: pip install playwright && playwright install chromium && python test-execution/ui_check.py"""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
URL = (ROOT / "app" / "index.html").as_uri()
results = []


def record(id, ok, actual):
    results.append({"id": id, "actual": actual, "status": "Pass" if ok else "Fail"})


with sync_playwright() as p:
    page = p.chromium.launch().new_page()
    page.goto(URL)
    box = page.locator("#appointeeBox")

    page.fill("#nomineeAge", "17")
    record("TC_UI_001", box.is_visible(), "Appointee field visible" if box.is_visible() else "Appointee field hidden")

    page.fill("#nomineeAge", "18")
    record("TC_UI_002", not box.is_visible(), "Appointee field hidden" if not box.is_visible() else "Appointee field visible")

    for f in ["#name", "#dob", "#mobile", "#email", "#pan", "#income", "#sa", "#nomineeName", "#nomineeAge"]:
        page.fill(f, "")
    page.click("button[type=submit]")
    err = page.locator("#result .err")
    lines = err.inner_text().count("\n") if err.count() else 0
    record("TC_UI_003", err.count() == 1 and lines >= 9, f"{err.count()} red box with {lines} error lines")

    page.fill("#mobile", "")
    page.type("#mobile", "123456789012345")
    val = page.input_value("#mobile")
    record("TC_UI_004", len(val) == 12, f"Field accepted {len(val)} characters")

(Path(__file__).parent / "ui_results.json").write_text(json.dumps(results, indent=2))
print("GUI:", ", ".join(f"{r['id']} {r['status']}" for r in results))
