import pytest
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from test_data.login_data import Username, Password
from test_data.login_data import Invalid_login_data


@pytest.mark.smoke
def test_login_valid_data(page: Page):
    login_pg = LoginPage(page)  # Create LoginPage object
    login_pg.opnlogin_pg()    # Open login page
    login_pg.login(Username, Password)   # Perform login
    page.wait_for_timeout(8000)
    dashboard_page = DashboardPage(page)   # Create DashboardPage object
    expect(dashboard_page.dashboard_hdng).to_be_visible()   # Verify dashboard heading
    expect(page).to_have_url("https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index")   # Verify dashboard URL

@pytest.mark.negative
@pytest.mark.parametrize("username,password",Invalid_login_data)
def test_login_invalid_data(page: Page, username, password):
    login_page = LoginPage(page)
    login_page.opnlogin_pg()  # Open login page
    login_page.login(username, password) # Enter invalid credentials
    page.wait_for_timeout(8000)
    expect(login_page.err_msg).to_be_visible()  # Verify error message
    expect(login_page.err_msg).to_have_text("Invalid credentials")

@pytest.mark.negative
def test_login_empty_data(page: Page):
    login_page = LoginPage(page)
    login_page.opnlogin_pg()   # Open login page
    login_page.btn_login()    # Click Login without entering credentials
    page.wait_for_timeout(8000)
    expect(login_page.req_msg).to_have_count(2)   # Verify required field validation messages