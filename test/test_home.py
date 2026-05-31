from playwright.sync_api import Page, expect
from pages.home_page import HomePage

def test_home_page_is_loaded(page: Page):
    # Inicializamos la clase
    home_page = HomePage(page)
    
    # Navegamos
    home_page.navigate()
    
    # Assert: Validamos que la URL sea la correcta
    expect(page).to_have_url("https://storedemo.testdino.com/")