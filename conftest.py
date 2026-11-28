import pytest

from pages.login_page import LoginPage
from test_data.login_data import Username, Password
from pages.pim_page import PIMPage
from pages.dashboard_page import DashboardPage


@pytest.fixture(scope="session")
def app_name():
    return "Orange HRM"

@pytest.fixture(scope="session")
def app_url():
    return"https://opensource-demo.orangehrmlive.com"

@pytest.fixture
def app_login(page):
    login_pg = LoginPage(page)
    login_pg.opnlogin_pg()
    login_pg.login(Username, Password)
    return page


@pytest.fixture
def employee_cleanup(app_login):

    # Store employees created during the test
    employees_to_delete = []

    # Function to register an employee for cleanup
    def register_employee(first_name, last_name):
        employees_to_delete.append((first_name, last_name))

    # Allow the test to execute
    yield register_employee

    # TEARDOWN: Delete registered employees
    dashboard_page = DashboardPage(app_login)
    dashboard_page.pimmodule_click()

    pim_page = PIMPage(app_login)

    for first_name, last_name in employees_to_delete:

        pim_page.search_employee(first_name)
        pim_page.delete_employee(first_name, last_name)

        print(
            f"Deleted employee: {first_name} {last_name}"
        )