from playwright.sync_api import Page, expect
from pages.sign_in_page import SignInPage

def test_sign_in_successful(page: Page):
    # Inicializamos la página de login correcta
    sign_in_page = SignInPage(page)
    
    # 1. Navegar a la página de login
    sign_in_page.navigate()
    
    # 2. Acción: Ingresar credenciales (usa un correo que ya hayas registrado)
    sign_in_page.sign_in("rebesm.04@gmail.com", "testdinoREBECA4-")
    
    # 3. Assert: Verificar que el login fue exitoso 
    expect(page).to_have_url("https://storedemo.testdino.com/")