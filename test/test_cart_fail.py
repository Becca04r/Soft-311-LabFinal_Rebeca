import re
from playwright.sync_api import Page, expect
from pages.cart_page import CartPage

def test_checkout_without_login_fails(page: Page):
    cart_page = CartPage(page)
    
    # 1. Preparación
    cart_page.navigate()
    
    # 2. Acción: Agregar al carrito
    cart_page.add_jbl_to_cart()
    
    # 3. Abrir el carrito
    cart_page.cart_icon.first.click()
    
    # 4. Intentar ir a checkout
    cart_page.click_checkout()
    
    expect(page).to_have_url(re.compile(r".*login"))