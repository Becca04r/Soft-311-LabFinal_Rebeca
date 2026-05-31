from playwright.sync_api import Page, expect

class ContactUsPage:
    def __init__(self, page: Page):
        self.page = page
        self.contact_link = page.get_by_test_id("header-menu-contact-us")
        self.heading = page.get_by_test_id("contact-us-heading")
        self.first_name_input = page.get_by_test_id("contact-us-first-name-input")
        self.last_name_input = page.get_by_test_id("contact-us-last-name-input")
        self.subject_input = page.get_by_test_id("contact-us-subject-input")
        self.message_input = page.get_by_test_id("contact-us-message-input")
        self.submit_button = page.get_by_test_id("contact-us-submit-button")
        
        self.success_message = page.get_by_test_id("contact-us-success-message")

    def navigate(self):
        self.page.goto("https://storedemo.testdino.com/")
        self.contact_link.click()
        expect(self.heading).to_be_visible()

    def fill_contact_form(self, first, last, subject, message):
        self.first_name_input.fill(first)
        self.last_name_input.fill(last)
        self.subject_input.fill(subject)
        self.message_input.fill(message)

    def submit(self):
        self.submit_button.click()

    def get_field_error(self, field_name):
        # field_name sería: "First Name", "Last Name", "Subject", "Message"
        return self.page.get_by_text(f"{field_name} is required.")