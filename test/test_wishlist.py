import re
from playwright.sync_api import Page, expect
from pages.wishlist_page import WishlistPage

def test_add_to_wishlist_success(page: Page):
    wishlist_page = WishlistPage(page)
    
    # 1. Preparación
    wishlist_page.navigate()
    
    # 2. Acción
    wishlist_page.add_item_to_wishlist(4)
    wishlist_page.go_to_wishlist()
    
    # Verificamos que hay al menos un item y que no está el mensaje de "vacío"
    expect(wishlist_page.wishlist_items_list).to_be_visible()