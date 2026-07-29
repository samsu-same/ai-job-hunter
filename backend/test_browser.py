from browser.browser_manager import BrowserManager
from tools.naukri_login import NaukriLogin
browser = BrowserManager()


browser.start()

login_tool = NaukriLogin(browser)
login_tool.login()

input("Press Enter to close...")

browser.stop()
