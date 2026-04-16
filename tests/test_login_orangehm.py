from playwright.sync_api import Page, expect
from pages.orangehrm_login_page import LoginPage
from pages.orangehrm_home_page import Homepage

def test_example(page:Page)->None:
    login_page=LoginPage(page)
    home_page= Homepage(page)
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.get_by_role("textbox", name="Username").fill("Admin")
    page.get_by_role("textbox", name="Password").fill("admin123")
    page.get_by_role("button", name="Login").click()

    home_page.is_upgrade_button_visible()
    home_page.click_performance()
    home_page.click_dashboard()