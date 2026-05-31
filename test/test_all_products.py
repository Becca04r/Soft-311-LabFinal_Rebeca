from playwright.sync_api import Page, expect
from pages.all_products_page import AllProductsPage

def test_search_existing_product_success(page: Page):
    all_products = AllProductsPage(page)
    
    # 1. Navegar
    all_products.navigate()
    
    # 2. Acción
    all_products.search_product("Rode NT1-A")
    
    # 3. Assert: Validar que el primer producto de la lista aparece
    expect(all_products.get_first_product_result()).to_be_visible()