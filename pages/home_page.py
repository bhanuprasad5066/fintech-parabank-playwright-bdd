"""ParaBank landing page object."""

import re

from playwright.sync_api import expect

from pages.base_page import BasePage


class HomePage(BasePage):
    """Page object for the ParaBank landing page and login panel."""

    def open(self) -> None:
        """Open the ParaBank landing page."""
        self.open_path("index.htm")

    def open_registration(self) -> None:
        """Navigate to customer registration."""
        self.locator("#loginPanel").get_by_role(
            "link",
            name="Register",
        ).click()

        expect(self.page).to_have_url(re.compile(r".*/register\.htm(?:;[^?]*)?(?:\?.*)?$"))

    def login(self, username: str, password: str) -> None:
        """Authenticate a customer through the browser login form."""

        logout_link = self.locator("#leftPanel").get_by_role(
            "link",
            name="Log Out",
        )

        # Clear any existing authenticated browser session.
        if logout_link.is_visible():
            logout_link.click()

        login_panel = self.locator("#loginPanel")
        expect(login_panel).to_be_visible()

        login_panel.locator("input[name='username']").fill(username)
        login_panel.locator("input[name='password']").fill(password)

        login_panel.get_by_role(
            "button",
            name="Log In",
        ).click()

        # Verify successful browser authentication.
        expect(self.locator("#leftPanel")).to_be_visible()

        expect(
            self.locator("#leftPanel").get_by_role(
                "link",
                name="Accounts Overview",
            )
        ).to_be_visible()

    def current_customer_text(self) -> str:
        """Return the customer welcome text displayed after login."""
        welcome = self.locator("#leftPanel .smallText")
        return welcome.inner_text().strip() if welcome.count() else "Welcome text not found"
