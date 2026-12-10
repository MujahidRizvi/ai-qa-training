from playwright.sync_api import expect
from test_data import testData


def TC_001_test_search_functionality(page):

    page.goto(testData["BASE_URL"])
    page.click(testData["SEARCH_BOX"])
    page.locator(testData["SEARCH_BOX"]).fill(testData["SEARCH_KEYWORD"])
    page.click(testData["SEARCH_BUTTON"])

    product_names = page.locator(testData["PROD_NAME"])

    for product_name in product_names.all():
        expect(product_name).to_contain_text(testData["EXPECTED_PROD_NAME"])

    print(testData["SUCCESS_TEXT_1"])


def TC_0017_test_contact_us_mandatory_fields(page):

    page.goto(testData["BASE_URL"])
    page.click(testData["CONTACT_US"])
    page.locator(testData["SEND_BTN"]).click()
    expect(page.locator(testData["FNAME_ERR"])).to_be_visible()
    expect(page.locator(testData["LNAME_ERR"])).to_be_visible()
    expect(page.locator(testData["EMAIL_ERR"])).to_be_visible()
    expect(page.locator(testData["SUB_ERR"])).to_be_visible()
    expect(page.locator(testData["MSG_ERR"])).to_be_visible()
    print(testData["SUCCESS_TEXT_5"])
    page.locator(testData["F_NAME"]).fill(testData["F_NAME_TXT"])
    expect(page.locator(testData["FNAME_ERR"])).to_be_hidden()
    expect(page.locator(testData["LNAME_ERR"])).to_be_visible()
    expect(page.locator(testData["EMAIL_ERR"])).to_be_visible()
    expect(page.locator(testData["SUB_ERR"])).to_be_visible()
    expect(page.locator(testData["MSG_ERR"])).to_be_visible()
    print(testData["SUCCESS_TEXT_6"])
