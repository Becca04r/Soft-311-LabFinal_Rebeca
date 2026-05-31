from playwright.sync_api import Page, expect
from pages.contact_us_page import ContactUsPage

def test_contact_us_validation_errors(page: Page):
    contact_page = ContactUsPage(page)
    
    # 1. Navegar a la página
    contact_page.navigate()
    
    # 2. Intentar enviar el formulario sin llenar nada
    contact_page.submit()
    
    # 3. Validar que cada campo muestra su error correspondiente
    expect(contact_page.get_field_error("First Name")).to_be_visible()
    expect(contact_page.get_field_error("Last Name")).to_be_visible()
    expect(contact_page.get_field_error("Subject")).to_be_visible()
    expect(contact_page.get_field_error("Message")).to_be_visible()