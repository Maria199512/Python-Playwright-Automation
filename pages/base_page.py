from playwright.sync_api import Page

class BasePage:
    def __init__(self, page:Page):
        self.page = page
    def navigate_to(self, url:str="/"):
        self.page.goto(url)
    def getpg_tile(self):
        return self.page.title()
    def reload_pg(self):
        self.page.reload()