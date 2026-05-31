from playwright.sync_api import Page, expect
from pages.about_us_page import AboutUsPage

def test_about_us_navigation(page: Page):
    about_page = AboutUsPage(page)
    
    # Navegar
    about_page.navigate()
    
    # Validar que el título "About Us" sea visible
    expect(about_page.get_heading()).to_be_visible()