import pytest
from playwright.sync_api import Browser, Page, sync_playwright


@pytest.fixture(scope="session")
def browser() -> Browser:
    """Launch one browser for the whole test session."""
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False, slow_mo=1000)
        yield browser
        browser.close()


@pytest.fixture
def page(browser: Browser) -> Page:
    """Give every test a fresh, isolated page (new context per test)."""
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()
