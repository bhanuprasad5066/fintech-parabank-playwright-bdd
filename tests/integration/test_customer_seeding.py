import pytest
from playwright.sync_api import expect

from core.browser_factory import BrowserFactory
from services.customer_seeder import CustomerSeeder


@pytest.mark.integration
def test_customer_registration_and_accounts_overview() -> None:
    with BrowserFactory.create(browser_name="chromium", headless=False) as browser_manager:
        page = browser_manager.page
        assert page is not None, "Browser page was not initialized"
        customer = CustomerSeeder(base_url="https://parabank.parasoft.com/parabank").seed(page)

        expect(page.locator("#rightPanel")).to_contain_text("Your account was created successfully")

        page.get_by_role("link", name="Accounts Overview").click()

        expect(page.locator("#accountTable")).to_be_visible()

        print(f"Successfully registered customer: {customer.username}")
