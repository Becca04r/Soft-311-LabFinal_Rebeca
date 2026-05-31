from playwright.sync_api import Page, expect
from pages.all_products_page import AllProductsPage

def test_search_non_existent_product(page: Page):
    all_products = AllProductsPage(page)
    
    # 1. Navegar
    all_products.navigate()
    
    # 2. Acción (Buscar algo que no existe)
    all_products.search_product("XYZ123")
    
    # 3. Assert (Validar que aparece el mensaje de error)
    expect(all_products.get_no_results_message()).to_be_visible()