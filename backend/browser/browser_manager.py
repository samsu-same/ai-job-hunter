import os

from playwright.sync_api import sync_playwright


class BrowserManager:
    def __init__(self):
        self.playwright = None
        self.browser = None
        self.page = None

    def start(self):
        self.playwright = sync_playwright().start()

        self.browser = self.playwright.chromium.launch(
            headless=False
        )

        self.page = self.browser.new_page(
            viewport={"width": 1400, "height": 900}
        )

    def goto(self, url):
        self.page.goto(url)

    def screenshot(self, name):
        os.makedirs("screenshots", exist_ok=True)
    
        self.page.screenshot(path=f"screenshots/{name}.png")

    def stop(self):
        self.browser.close()
        self.playwright.stop()