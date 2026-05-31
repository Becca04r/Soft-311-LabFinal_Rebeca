from playwright.sync_api import Page, expect

class SignInPage:
    def __init__(self, page: Page):
        self.page = page
        self.user_icon = page.get_by_test_id("header-user-icon")
        self.email_input = page.get_by_test_id("login-email-input")
        self.password_input = page.get_by_test_id("login-password-input")
        self.submit_button = page.get_by_test_id("login-submit-button")
        self.login_title = page.get_by_test_id("login-title")

    def navigate(self):
        
        self.page.goto("https://storedemo.testdino.com/")
        self.user_icon.click()
        # Aseguramos que estamos en el formulario esperando a que el título sea visible
        expect(self.login_title).to_be_visible(timeout=10000)

    def sign_in(self, email, password):
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.submit_button.click()
        
    def verify_error_message(self, expected_message: str):
        """Verifica que el mensaje de error aparezca en la pantalla."""
        
        error_element = self.page.get_by_text(expected_message)
        expect(error_element).to_be_visible()