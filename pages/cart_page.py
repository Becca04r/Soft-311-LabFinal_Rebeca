from playwright.sync_api import Page, expect

class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.product_link = page.get_by_test_id("featured-products-section").get_by_role("link", name="dp JBL Charge 4 Bluetooth")
        self.add_to_cart_button = page.get_by_test_id("add-to-cart-button")
        
        
        self.cart_icon = page.get_by_test_id("header-cart-icon")
        
        self.view_cart_button = page.get_by_test_id("view-cart-button")
        self.cart_item_name = page.get_by_test_id("cart-item-header")


    def navigate(self):
        self.page.goto("https://storedemo.testdino.com/")

    def add_jbl_to_cart(self):
        self.product_link.click()
        self.add_to_cart_button.click()

    def open_cart(self):
        self.cart_icon.click()
        self.view_cart_button.click()

    def verify_product_in_cart(self):
        # Validar la URL
        expect(self.page).to_have_url("https://storedemo.testdino.com/cart")
        # Validar que el producto está presente
        expect(self.cart_item_name).to_be_visible()
        
    def click_checkout(self):
        """Intenta ir a checkout."""
        self.page.get_by_test_id("checkout-button").click()