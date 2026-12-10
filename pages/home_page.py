"""ParaBank landing page object."""

import re

from playwright.sync_api import expect

from pages.base_page import BasePage


class HomePage(BasePage):
    def open(self) -> None:
        self.open_path("index.htm")
        expect(self.locator("#loginPanel")).to_be_visible()

    def open_registration(self) -> None:
        self.locator("#loginPanel").get_by_role("link", name="Register").click()
        expect(self.page).to_have_url(re.compile(r".*/register\.htm(?:;[^?]*)?(?:\?.*)?$"))
