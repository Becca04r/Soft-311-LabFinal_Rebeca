import time
from playwright.sync_api import Page
from pages.sign_up_page import SignUpPage

def test_sign_up_fail_duplicate_email(page: Page):
    sign_up_page = SignUpPage(page)
    
    # Un correo único para el primer registro exitoso
    unique_email = f"test_{int(time.time())}@gmail.com"
    # Un correo que ya sabemos que existirá tras el primer paso
    duplicate_email = "repetido@gmail.com"
    
    # 1. Primer intento (Registro exitoso con unique_email)
    sign_up_page.navigate_to_signup()
    sign_up_page.sign_up("tester1", "qa", unique_email, "testerQA1234.")
    
    
    # 2. Segundo intento (Intentar registrar el mismo email REPETIDO)
    sign_up_page.navigate_to_signup()
    sign_up_page.sign_up("tester2", "qa", duplicate_email, "safeTEST6789.")
    
    # 3. Registrar de nuevo el MISMO para que falle
    sign_up_page.navigate_to_signup()
    sign_up_page.sign_up("tester3", "qa", duplicate_email, "safeTEST6789.")
    
    # 4. Validar el mensaje de error
    sign_up_page.verify_error_message()