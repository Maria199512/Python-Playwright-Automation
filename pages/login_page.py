from playwright.sync_api import Page
from pages.base_page import BasePage

class LoginPage(BasePage):
    def __init__ (self, page:Page):
        super().__init__(page)

        #page locators
        self.login_heading = page.get_by_role("heading", name="Login")
        self.username = page.get_by_placeholder("username")
        self.password = page.get_by_placeholder("password")
        self.login_btn = page.get_by_role("button", name="Login")
        self.err_msg = page.get_by_text("Invalid credentials", exact=True)
        self.req_msg = page.get_by_text("Required", exact=True)

        #Actions

    def open_login_pg(self):
        self.navigate_to("/")
    def input_username(self, username:str):
        self.username.fill(username)
    def input_password(self, password:str):
        self.password.fill(password)
    def btn_login(self):
        self.login_btn.click()

    def login(self, username:str, password:str):
        self.input_username(username)
        self.input_password(password)
        self.btn_login()

