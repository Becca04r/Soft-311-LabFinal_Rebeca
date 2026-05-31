import re
from playwright.sync_api import Page, expect

class WishlistPage:
    def __init__(self, page: Page):
        self.page = page
        # Locators
        self.wishlist_buttons = page.get_by_test_id("wishlist-button")
        self.wishlist_icon = page.get_by_test_id("header-wishlist-icon")
        
        self.wishlist_items_list = page.get_by_role("heading", name="Rode NT1-A Condenser Mic") 
        self.empty_message = page.get_by_text("Your wishlist is empty")

    def navigate(self):
        self.page.goto("https://storedemo.testdino.com/")

    def add_item_to_wishlist(self, index: int = 4):
        """Agrega un producto a la lista de deseos mediante su índice."""
        button = self.wishlist_buttons.nth(index)
        expect(button).to_be_visible()
        button.click()

    def go_to_wishlist(self):
        """Navega a la página de wishlist."""
        self.wishlist_icon.click()
        
        expect(self.page).to_have_url(re.compile(".*wishlist"))

    def get_wishlist_count(self):
        """Retorna cuántos items hay en la wishlist actual."""
        return self.wishlist_items_list.count()

    def is_item_in_wishlist(self, product_name: str):
        """Verifica si un producto específico está en la lista por su nombre."""
        return self.page.get_by_text(product_name).is_visible()