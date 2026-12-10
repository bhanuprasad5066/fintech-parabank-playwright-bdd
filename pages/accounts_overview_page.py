"""ParaBank account-overview page object."""

from playwright.sync_api import expect

from pages.base_page import BasePage


class AccountsOverviewPage(BasePage):
    def open(self) -> None:
        self.locator("#leftPanel").get_by_role("link", name="Accounts Overview").click()
        expect(self.locator("#accountTable")).to_be_visible()

    def account_rows(self) -> int:
        return self.locator("#accountTable tbody tr").count()
