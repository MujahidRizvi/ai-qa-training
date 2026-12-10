from playwright.sync_api import Page, expect

from pages.contact_page import ContactPage
from test_data import testData


class HomePage:
    def __init__(self, page: Page):
        self.page = page
        self.search_box = page.locator('[data-test="search-query"]')
        self.search_button = page.locator('[data-test="search-submit"]')
        self.product_names = page.locator('[data-test="product-name"]')
        self.contact_us_link = page.locator('[data-test="nav-contact"]')

    def open(self) -> None:
        self.page.goto(testData["BASE_URL"])
        self.wait_until_ready()

    def wait_until_ready(self) -> None:
        expect(self.search_box).to_be_visible()

    def search_for_product(self, keyword: str) -> None:
        self.search_box.fill(keyword)
        self.search_button.click()

    def open_contact_page(self) -> ContactPage:
        self.contact_us_link.click()
        contact_page = ContactPage(self.page)
        contact_page.wait_until_ready()
        return contact_page
