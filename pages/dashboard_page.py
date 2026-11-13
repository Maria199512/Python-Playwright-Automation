from playwright.sync_api import Page
from pages.base_page import BasePage


class DashboardPage(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)

        # Dashboard page locators
        self.dashboard_heading = page.get_by_role("heading", name="Dashboard")
        self.pim_menu= page.get_by_text("PIM", exact=True)

    # Dashboard page actions
    def dashboard_displayed(self):
        return self.dashboard_heading.is_visible()
    def pim_module_click(self):
        self.pim_menu.click()