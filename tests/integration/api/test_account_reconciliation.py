"""Reconcile customer and account data between UI and API."""

from collections.abc import Generator
from decimal import Decimal

import pytest
from playwright.sync_api import Page

from api import APIClient, ParaBankService
from pages.accounts_overview_page import AccountsOverviewPage
from pages.home_page import HomePage
from services.customer_seeder import CustomerSeeder
from test_data.customer_factory import CustomerRegistrationData

BASE_URL = "https://parabank.parasoft.com/parabank"
API_BASE_URL = f"{BASE_URL}/services/bank"


def extract_integer_id(
    record: dict[str, object],
    field_name: str = "id",
) -> int:
    """Extract and validate an integer ID from an API response."""

    value = record.get(field_name)

    if isinstance(value, bool) or not isinstance(value, (int | str)):
        raise ValueError(f"API response contains an invalid {field_name}")

    try:
        return int(value)
    except ValueError as exc:
        raise ValueError(f"API response contains an invalid {field_name}") from exc


@pytest.fixture
def api_service() -> Generator[ParaBankService, None, None]:
    """Create a ParaBank API service."""

    client = APIClient(
        base_url=API_BASE_URL,
        timeout=15.0,
    )

    yield ParaBankService(client)

    client.close()


@pytest.fixture
def seeded_customer(
    browser_page: Page,
) -> CustomerRegistrationData:
    """Register a unique customer through the ParaBank UI."""

    seeder = CustomerSeeder(BASE_URL)

    return seeder.seed(browser_page)


@pytest.fixture
def authenticated_customer(
    api_service: ParaBankService,
    seeded_customer: CustomerRegistrationData,
) -> dict[str, object]:
    """Authenticate the seeded customer and retrieve customer details."""

    customer = api_service.login(
        seeded_customer.username,
        seeded_customer.password,
    )

    return customer


@pytest.mark.integration
def test_customer_details_match_api(
    authenticated_customer: dict[str, object],
    seeded_customer: CustomerRegistrationData,
) -> None:
    """Verify the API customer identity matches registration data."""

    assert authenticated_customer["firstName"] == seeded_customer.first_name
    assert authenticated_customer["lastName"] == seeded_customer.last_name


@pytest.mark.integration
def test_customer_accounts_exist_in_api(
    api_service: ParaBankService,
    authenticated_customer: dict[str, object],
) -> None:
    """Verify that the registered customer has API accounts."""

    customer_id = extract_integer_id(authenticated_customer)

    accounts = api_service.get_customer_accounts(customer_id)

    assert accounts, f"No accounts found for customer {customer_id}"


@pytest.mark.integration
def test_account_balance_is_valid(
    api_service: ParaBankService,
    authenticated_customer: dict[str, object],
) -> None:
    """Verify that customer account balances are valid."""

    customer_id = extract_integer_id(authenticated_customer)

    accounts = api_service.get_customer_accounts(customer_id)

    assert accounts

    for account in accounts:
        account_id = extract_integer_id(account)

        details = api_service.get_account(account_id)

        returned_account_id = extract_integer_id(details)

        assert returned_account_id == account_id

        balance = Decimal(str(details["balance"]))

        assert balance >= Decimal("0")


@pytest.mark.integration
def test_ui_account_balances_match_api(
    browser_page: Page,
    api_service: ParaBankService,
    authenticated_customer: dict[str, object],
    seeded_customer: CustomerRegistrationData,
) -> None:
    """Compare account IDs and balances between UI and API."""

    # Step 1: Identify the customer authenticated through the API.
    customer_id = extract_integer_id(authenticated_customer)

    # Step 2: Retrieve the customer's accounts through the API.
    accounts = api_service.get_customer_accounts(customer_id)

    assert accounts, "No accounts returned by the API"

    # Step 3: Authenticate the browser as the same seeded customer.
    home_page = HomePage(browser_page, BASE_URL)
    home_page.open()

    home_page.login(
        seeded_customer.username,
        seeded_customer.password,
    )
    print("\n--- CUSTOMER LOGIN DIAGNOSTICS ---")
    print("Expected customer:", seeded_customer.full_name)
    print("Browser URL:", browser_page.url)
    print("Browser welcome text:", home_page.current_customer_text())
    print(
        "Accounts Overview link visible:",
        browser_page.locator("#leftPanel")
        .get_by_role("link", name="Accounts Overview")
        .is_visible(),
    )
    print("--- END CUSTOMER LOGIN DIAGNOSTICS ---\n")

    # Step 4: Navigate to Accounts Overview.
    accounts_page = AccountsOverviewPage(
        browser_page,
        BASE_URL,
    )

    accounts_page.open()
    browser_page.wait_for_load_state("networkidle")
    browser_page.wait_for_timeout(1500)

    # Step 5: Extract account information from the UI.
    ui_accounts = accounts_page.account_details()

    assert ui_accounts, "No accounts displayed in the UI"

    ui_account_map = {
        account["account_id"]: Decimal(account["balance"].replace("$", "").replace(",", "").strip())
        for account in ui_accounts
    }

    # Step 6: Compare account IDs and balances.
    for account in accounts:
        account_id = str(extract_integer_id(account))

        api_details = api_service.get_account(int(account_id))

        api_balance = Decimal(str(api_details["balance"]))

        assert account_id in ui_account_map, f"Account {account_id} exists in API but not in UI"

        assert ui_account_map[account_id] == api_balance, (
            f"Balance mismatch for account {account_id}: "
            f"UI={ui_account_map[account_id]}, "
            f"API={api_balance}"
        )
