from playwright.sync_api import expect

from pages.base_page import BasePage


class AccountsOverviewPage(BasePage):
    """Page object for the ParaBank accounts overview page."""

    def open(self) -> None:
        self.locator("#leftPanel").get_by_role(
            "link",
            name="Accounts Overview",
        ).click()

        expect(self.locator("#accountTable")).to_be_visible()

    def account_rows(self) -> int:
        """Return the number of account rows displayed."""
        return self.locator("#accountTable tbody tr").count()

    def account_details(self) -> list[dict[str, str]]:
        """Extract actual account IDs and balances, excluding summary rows."""
        table = self.locator("#accountTable")
        expect(table).to_be_visible()

        accounts: list[dict[str, str]] = []

        rows = table.locator("tbody tr")
        for index in range(rows.count()):
            cells = rows.nth(index).locator("td")

            if cells.count() < 2:
                continue

            account_link = cells.nth(0).locator("a")

            # Ignore summary rows such as Total.
            if account_link.count() == 0:
                continue

            account_id = account_link.inner_text().strip()
            balance = cells.nth(1).inner_text().strip()

            accounts.append(
                {
                    "account_id": account_id,
                    "balance": balance,
                }
            )

        return accounts
