import re
from playwright.sync_api import Page, expect
from pages.sign_in_page import SignInPage

def test_sign_in_failed_with_wrong_password(page: Page):
    sign_in_page = SignInPage(page)
    
    # 1. Navegar
    sign_in_page.navigate()
    
    # 2. Acción: Ingresar correo correcto pero contraseña incorrecta
    sign_in_page.sign_in("rebesm.04@gmail.com", "wrinfgh4")
    
    # 3. Validación: Verificar el mensaje de error
    sign_in_page.verify_error_message("Invalid credentials")
    
    # 4. Assert extra: Verificar que seguimos en la página de login
    expect(page).to_have_url(re.compile(r".*login"))