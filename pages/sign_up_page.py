from playwright.sync_api import Page, expect

class SignUpPage:
    def __init__(self, page: Page):
        self.page = page
        self.user_icon = page.get_by_test_id("header-user-icon")
        self.signup_link = page.get_by_test_id("login-signup-link")
        self.signup_title = page.get_by_test_id("signup-title")
        
        # Inputs
        self.first_name = page.get_by_test_id("signup-firstname-input")
        self.last_name = page.get_by_test_id("signup-lastname-input")
        self.email = page.get_by_test_id("signup-email-input")
        self.password = page.get_by_test_id("signup-password-input")
        self.submit_button = page.get_by_test_id("signup-submit-button")
        
        # Mensaje de éxito
        self.success_message = page.get_by_text("Account created successfully")

    def navigate_to_signup(self):
        self.page.goto("https://storedemo.testdino.com/")
        self.user_icon.click()
        self.signup_link.click()
        expect(self.signup_title).to_be_visible()

    def sign_up(self, first, last, email, password):
        self.first_name.fill(first)
        self.last_name.fill(last)
        self.email.fill(email)
        self.password.fill(password)
        self.submit_button.click()

    def verify_success(self):
        expect(self.success_message).to_be_visible()
    
    def verify_login_page(self):
        # Según el codegen, al tener éxito el registro, te lleva al login
        expect(self.page.get_by_test_id("login-title")).to_be_visible()

    def verify_error_message(self):
        # Este es el error que aparece cuando el correo ya existe
        expect(self.page.get_by_text("User already Exist")).to_be_visible()