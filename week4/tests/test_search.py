from playwright.sync_api import Page, expect

from pages.home_page import HomePage
from test_data import testData


def test_tc_001_search_functionality(page: Page):
    home_page = HomePage(page)
    home_page.open()

    home_page.search_for_product(testData["SEARCH_KEYWORD"])

    # Retrying check: waits until the filtered results have rendered,
    # so the loop below never runs on the old, unfiltered list.
    expect(home_page.product_names.first).to_contain_text(
        testData["EXPECTED_PROD_NAME"]
    )

    for product_name in home_page.product_names.all():
        expect(product_name).to_contain_text(testData["EXPECTED_PROD_NAME"])

    print(testData["SUCCESS_TEXT_1"])
