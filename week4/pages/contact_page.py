from playwright.sync_api import Page, expect


class ContactPage:
    def __init__(self, page: Page):
        self.page = page
        self.first_name_input = page.locator('[data-test="first-name"]')
        self.send_button = page.locator('[data-test="contact-submit"]')

        self.first_name_error = page.locator('[data-test="first-name-error"]')
        self.last_name_error = page.locator('[data-test="last-name-error"]')
        self.email_error = page.locator('[data-test="email-error"]')
        self.subject_error = page.locator('[data-test="subject-error"]')
        self.message_error = page.locator('[data-test="message-error"]')

    def wait_until_ready(self) -> None:
        expect(self.send_button).to_be_visible()

    def submit_empty_form(self) -> None:
        self.send_button.click()

    def fill_first_name(self, first_name: str) -> None:
        self.first_name_input.fill(first_name)
