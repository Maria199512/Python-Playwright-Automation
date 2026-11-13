
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage


def test_verify_orangehrm_login_page(page: Page):

    login_pg = LoginPage(page)
    login_pg.open_login_pg()



    # # Open OrangeHRM application
    # page.goto("/")

    #  Verify page title
    expect(page).to_have_title("OrangeHRM")
    expect(login_pg.login_heading).to_be_visible()
    expect(login_pg.username).to_be_visible()
    expect(login_pg.password).to_be_visible()
    expect(login_pg.login_btn).to_be_visible()
    page.wait_for_timeout(5000)
    #
    # # Verify login heading
    # login_heading = page.get_by_role("heading", name="Login")
    #
    # expect(login_heading).to_be_visible()
    #
    # # Verify username field
    # username = page.get_by_placeholder("Username")
    #
    # expect(username).to_be_visible()
    #
    # # Verify password field
    # password = page.get_by_placeholder("Password")
    #
    # expect(password).to_be_visible()
    #
    # # Verify login button
    # login_button = page.get_by_role("button", name="Login")
    #
    # expect(login_button).to_be_visible()
