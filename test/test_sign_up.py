import time
from playwright.sync_api import Page, expect
from pages.sign_up_page import SignUpPage

def test_sign_up_success(page: Page):
    sign_up_page = SignUpPage(page)
    
    # Generar un correo único usando el tiempo actual
    timestamp = int(time.time())
    unique_email = f"testuser_{timestamp}@example.com"
    
    # 1. Navegar
    sign_up_page.navigate_to_signup()
    
    # 2. Acción: Registrarse con el correo único
    sign_up_page.sign_up("rebeca", "tester", unique_email, "safeTEST235.")
    
    sign_up_page.verify_success()