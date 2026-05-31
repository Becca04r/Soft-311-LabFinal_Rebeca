from playwright.sync_api import Page

class AboutUsPage:
    def __init__(self, page: Page):
        self.page = page
        self.heading = page.get_by_test_id("about-us-mission-title")

    def navigate(self):
        self.page.goto("https://storedemo.testdino.com/about-us")

    def get_heading(self):
        return self.heading