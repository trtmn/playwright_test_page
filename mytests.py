import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://trtmn.github.io/playwright_test_page/")
    expect(page.get_by_role("region", name="Forms section")).to_be_visible()

    page.get_by_text("This page contains various").click()
    page.get_by_role("heading", name="Navigation Links").click()
    page.get_by_text("This page contains various").click()
    page.get_by_text("This page contains various").click()
    expect(page.get_by_role("textbox", name="Full Name")).to_be_empty();
    page.close()

    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)
