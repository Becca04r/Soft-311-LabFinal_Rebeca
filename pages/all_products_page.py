from playwright.sync_api import Page

class AllProductsPage:
    def __init__(self, page: Page):
        self.page = page
        self.search_input = page.get_by_test_id("all-products-search-input")
        
        self.product_item = page.get_by_role("link", name="Rode NT1-A Condenser Mic")
        self.no_results_message = page.get_by_test_id("all-products-no-products-found-title")

    def navigate(self):
        self.page.goto("https://storedemo.testdino.com/products")

    def search_product(self, product_name):
        self.search_input.fill(product_name)
        self.search_input.press("Enter")

    def get_no_results_message(self):
        return self.page.get_by_test_id("all-products-no-products-found-title")

    # NUEVO: Función para el test exitoso
    def get_first_product_result(self):
        return self.product_item.first