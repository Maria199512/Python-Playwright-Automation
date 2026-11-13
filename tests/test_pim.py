from playwright.sync_api import Page, expect
import pytest

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.pim_page import PIMPage

from test_data.login_data import Username, Password
from test_data.employee_data import generate_employee_data


@pytest.mark.regression
def test_add_employee(page: Page):

    # Generate unique employee data
    first_name, last_name = generate_employee_data()

    # Create LoginPage object
    login_page = LoginPage(page)

    # Open login page
    login_page.open_login_pg()

    # Login to OrangeHRM
    login_page.login(Username, Password)

    # Create DashboardPage object
    dashboard_page = DashboardPage(page)

    # Navigate to PIM module
    dashboard_page.pim_module_click()

    # Create PIMPage object
    pim_page = PIMPage(page)

    # Click Add button
    pim_page.click_add_employee()

    # Add employee
    pim_page.add_employee(first_name, last_name)

    # Verify successful employee creation
    expect(pim_page.success_message).to_be_visible()