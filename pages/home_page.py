from playwright.sync_api import Page

class HomePage:
    def __init__(self, page: Page):
        self.page = page
        # Selectores de la Home
        self.user_icon = page.get_by_test_id("header-user-icon")
        self.contact_us_link = page.get_by_role("link", name="Contact Us")
        
        self.all_products_link = page.get_by_role("link", name="All Products")

    def navigate(self):
        self.page.goto("https://storedemo.testdino.com/")
        self.page.wait_for_load_state("networkidle")

    def get_featured_product(self, product_name: str):
        
        return self.page.get_by_role("heading", name=product_name, exact=True)

    def click_contact_us(self):
        self.contact_us_link.click()

    def click_user_icon(self):
        self.user_icon.click()