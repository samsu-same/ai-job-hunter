from browser.browser_manager import BrowserManager


class LoginTool:

    def __init__(self, browser: BrowserManager):
        self.browser = browser

    def login(self):
        raise NotImplementedError