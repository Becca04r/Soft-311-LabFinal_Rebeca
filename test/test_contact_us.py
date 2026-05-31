from playwright.sync_api import Page, expect

from pages.contact_us_page import ContactUsPage



def test_contact_us_success(page: Page):

    contact_page = ContactUsPage(page)

   

    # 1. Navegar

    contact_page.navigate()

   

    # 2. Llenar y enviar

    contact_page.fill_contact_form("qa", "tester", "bug", "test1234 test")

    contact_page.submit()

   

# 3. Assert: Verificar que el mensaje de éxito aparece usando su ID único

    expect(page.get_by_test_id("contact-us-success-message")).to_be_visible() 

