from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class PIMPage(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)

        # PIM page locators
        self.add_btn = page.get_by_role("button", name="Add")

        # Add Employee form locators
        self.first_name = page.get_by_placeholder("First Name")
        self.middle_name = page.get_by_placeholder("Middle Name")
        self.last_name = page.get_by_placeholder("Last Name")

        self.save_btn = page.get_by_role("button", name="Save")

        self.success_msg = page.get_by_text("Successfully Saved", exact=True)

        # Employee List locators
        self.employee_name_search = page.get_by_placeholder("Type for hints...").first
        self.search_btn = page.get_by_role("button", name="Search")
        self.reset_btn = page.get_by_role("button", name="Reset")
        self.employee_table = page.locator(".oxd-table-body")

    # PIM page actions
    def click_add_employee(self):
        self.add_btn.click()

    def enter_first_name(self, first_name: str):
        self.first_name.fill(first_name)

    def enter_middle_name(self, middle_name: str):
        self.middle_name.fill(middle_name)

    def enter_last_name(self, last_name: str):
        self.last_name.fill(last_name)

    def click_save(self):
        self.save_btn.click()

    def add_employee(self, first_name: str, last_name: str):
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.click_save()

    def search_employee(self, first_name: str):
        self.employee_name_search.fill(first_name)

        # Select the matching autocomplete suggestion
        suggestion = self.page.get_by_role("option").filter(has_text=first_name)

        suggestion.click()

        # Click Search
        self.search_btn.click()

    def get_employee_row(self, first_name: str, last_name: str):
        return self.employee_table.get_by_role("row").filter(has_text=first_name).filter(has_text=last_name)

    def delete_employee(self, first_name: str, last_name: str):
        # Find the employee row
        employee_row = self.get_employee_row(first_name, last_name)

        # # Select the employee checkbox

        employee_checkbox = employee_row.locator("span.oxd-checkbox-input")
        employee_checkbox.click()

        # Click Delete
        self.page.get_by_role("button", name="Delete").click()

        # Confirm deletion
        self.page.get_by_role("button", name="Yes, Delete").click()
        expect(self.get_employee_row(first_name, last_name)).to_have_count(0)