from playwright.sync_api import Page, expect
from pages.cart_page import CartPage

def test_add_to_cart_success(page: Page):
    cart_page = CartPage(page)
    
    # 1. Navegar
    cart_page.navigate()
    
    # 2. Acción
    cart_page.add_jbl_to_cart()
    cart_page.open_cart()
    
    # 3. Validación
    cart_page.verify_product_in_cart()