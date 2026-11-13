from playwright.sync_api import Page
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

        self.success_message = page.get_by_text("Successfully Saved", exact=True)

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