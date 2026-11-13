import pytest
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from test_data.login_data import Username, Password
from test_data.login_data import Invalid_login_data


@pytest.mark.smoke
def test_verify_successful_login(page: Page):

    # Create LoginPage object
    login_pg = LoginPage(page)

    # Open login page
    login_pg.open_login_pg()

    # Perform login
    login_pg.login(Username, Password)
    page.wait_for_timeout(8000)

    # Create DashboardPage object
    dashboard_page = DashboardPage(page)

    # Verify dashboard heading
    expect(dashboard_page.dashboard_heading).to_be_visible()

    # Verify dashboard URL
    expect(page).to_have_url("https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index")

@pytest.mark.negative
@pytest.mark.parametrize("username,password",Invalid_login_data)
def test_login_with_invalid_data(page: Page, username, password):
    login_page = LoginPage(page)

        # Open login page
    login_page.open_login_pg()

        # Enter invalid credentials
    login_page.login(username, password)
    page.wait_for_timeout(8000)
        # Verify error message
    expect(login_page.err_msg).to_be_visible()

    expect(login_page.err_msg).to_have_text("Invalid credentials")

@pytest.mark.negative
def test_login_with_empty_data(page: Page):
    login_page = LoginPage(page)

        # Open login page
    login_page.open_login_pg()

        # Click Login without entering credentials
    login_page.btn_login()
    page.wait_for_timeout(8000)
        # Verify required field validation messages
    expect(login_page.req_msg).to_have_count(2)

    #expect(login_page.req_msg).to_have_text("Required")