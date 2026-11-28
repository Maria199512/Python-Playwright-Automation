from playwright.sync_api import Page, expect
import pytest

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.pim_page import PIMPage

from test_data.login_data import Username, Password
from test_data.employee_data import generate_employee_data, Employee_testdata, generate_random_employee_data


@pytest.mark.regression
def test_add_employee(app_login: Page):
    first_name, last_name = generate_employee_data()  # Generate unique employee data
    page = app_login
    dashboard_page = DashboardPage(page)  # Create DashboardPage object
    dashboard_page.pimmodule_click()  # Navigate to PIM module
    pim_page = PIMPage(page)   # Create PIMPage object
    pim_page.click_add_employee()   # Click Add button
    pim_page.add_employee(first_name, last_name)   # Add employee
    expect(pim_page.success_msg).to_be_visible()  # Verify successful employee creation

@pytest.mark.regression
def test_add_search_employee(app_login: Page, employee_cleanup):
    first_name, last_name = generate_employee_data()  # Generate unique employee data
    page = app_login
    dashboard_page = DashboardPage(page)  # Navigate to PIM
    dashboard_page.pimmodule_click()
    pim_page = PIMPage(page)   # Create PIM page object

    # Add employee
    pim_page.click_add_employee()
    pim_page.add_employee(first_name, last_name)
    #page.wait_for_timeout(8000)

    # Verify successful employee creation
    expect(pim_page.success_msg).to_be_visible()

    # Register employee for automatic cleanup
    employee_cleanup(first_name, last_name)

    page.wait_for_timeout(8000)

    # Navigate back to PIM Employee List
    dashboard_page.pimmodule_click()

    # Search for the created employee
    pim_page.search_employee(first_name)

    page.wait_for_timeout(8000)

    # Verify employee appears in search results
    employee_row = pim_page.get_employee_row(first_name, last_name)
    page.wait_for_timeout(8000)
    expect(employee_row).to_be_visible()
    page.wait_for_timeout(8000)

    # Verify employee name
    expect(employee_row).to_contain_text(first_name)
    expect(employee_row).to_contain_text(last_name)

@pytest.mark.regression
@pytest.mark.parametrize("first_name, last_name",Employee_testdata)
def test_add_multiple_employees(app_login: Page,first_name,last_name):

    page = app_login

    # Navigate to PIM
    dashboard_page = DashboardPage(page)
    dashboard_page.pimmodule_click()

    # Create PIM page object
    pim_page = PIMPage(page)

    # Click Add Employee
    pim_page.click_add_employee()

    # Add employee
    pim_page.add_employee(first_name, last_name)

    # Verify successful employee creation
    expect(pim_page.success_msg).to_be_visible()

@pytest.mark.regression
def test_add_employee_random_data(app_login: Page):

    # Generate unique employee data
    first_name, last_name = generate_random_employee_data()

    page = app_login

    # Navigate to PIM
    dashboard_page = DashboardPage(page)
    dashboard_page.pimmodule_click()

    # Create PIM page object
    pim_page = PIMPage(page)

    # Add employee
    pim_page.click_add_employee()
    pim_page.add_employee(first_name, last_name)

    # Verify successful employee creation
    expect(pim_page.success_msg).to_be_visible()