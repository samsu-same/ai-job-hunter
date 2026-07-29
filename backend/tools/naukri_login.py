from playwright.sync_api import TimeoutError
from tools.login_tool import LoginTool
from config.settings import (
    NAUKRI_EMAIL,
    NAUKRI_PASSWORD,
)


class NaukriLogin(LoginTool):

    def login(self):
        page = self.browser.page

        print("Opening Naukri...")
        page.goto("https://www.naukri.com")
        page.wait_for_load_state("networkidle")

        try:
            # Click Login button
            page.get_by_role("link", name="Login").click(timeout=10000)

            # Wait for login popup/form
            page.wait_for_timeout(1000)

            # Fill Email
            page.locator("input[type='text']").fill(NAUKRI_EMAIL)

            # Fill Password
            page.locator("input[type='password']").fill(NAUKRI_PASSWORD)

            # Click Login button inside the form
            page.locator("button[type='submit']").click()

            # Wait for login to complete
            page.wait_for_load_state("networkidle")

            self.browser.screenshot("naukri_logged_in")

            print("✅ Login successful!")

        except TimeoutError:
            print("❌ Login page did not load.")

        except Exception as e:
            print(f"❌ Login failed: {e}")
            self.browser.screenshot("login_error")