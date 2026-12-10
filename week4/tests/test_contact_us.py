from playwright.sync_api import Page, expect

from pages.home_page import HomePage
from test_data import testData


def test_tc_0017_contact_us_mandatory_fields(page: Page):
    home_page = HomePage(page)
    home_page.open()
    contact_page = home_page.open_contact_page()

    contact_page.submit_empty_form()

    expect(contact_page.first_name_error).to_be_visible()
    expect(contact_page.last_name_error).to_be_visible()
    expect(contact_page.email_error).to_be_visible()
    expect(contact_page.subject_error).to_be_visible()
    expect(contact_page.message_error).to_be_visible()
    print(testData["SUCCESS_TEXT_5"])

    contact_page.fill_first_name(testData["F_NAME_TXT"])

    expect(contact_page.first_name_error).to_be_hidden()
    expect(contact_page.last_name_error).to_be_visible()
    expect(contact_page.email_error).to_be_visible()
    expect(contact_page.subject_error).to_be_visible()
    expect(contact_page.message_error).to_be_visible()
    print(testData["SUCCESS_TEXT_6"])
