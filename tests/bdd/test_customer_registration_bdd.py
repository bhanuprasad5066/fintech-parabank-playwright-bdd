"""BDD step definitions for customer registration."""

from playwright.sync_api import Page
from pytest_bdd import given, scenarios, then, when

from pages.accounts_overview_page import AccountsOverviewPage
from pages.home_page import HomePage
from pages.registration_page import RegistrationPage
from test_data.customer_factory import (
    CustomerDataFactory,
    CustomerRegistrationData,
)

BASE_URL = "https://parabank.parasoft.com/parabank"

scenarios("../../features/customer_registration.feature")


@given("the ParaBank application is available")
def application_is_available(browser_page: Page) -> None:
    """Open the ParaBank landing page."""
    home_page = HomePage(browser_page, BASE_URL)
    home_page.open()


@given("I am on the customer registration page")
def customer_registration_page(browser_page: Page) -> None:
    """Navigate to customer registration."""
    home_page = HomePage(browser_page, BASE_URL)
    home_page.open_registration()


@when("I submit valid customer registration details")
def submit_customer_registration(
    browser_page: Page,
    scenario_context: dict[str, object],
) -> None:
    """Generate and submit a unique customer."""
    customer = CustomerDataFactory().create_customer()

    registration_page = RegistrationPage(browser_page, BASE_URL)
    registration_page.register(customer)

    scenario_context["customer"] = customer


@then("my customer account should be created successfully")
def customer_account_created(
    browser_page: Page,
    scenario_context: dict[str, object],
) -> None:
    """Verify successful registration."""
    customer = scenario_context["customer"]

    assert isinstance(customer, CustomerRegistrationData)

    registration_page = RegistrationPage(browser_page, BASE_URL)
    registration_page.assert_registration_succeeded(customer)


@then("I should be able to access the accounts overview")
def accounts_overview_is_accessible(browser_page: Page) -> None:
    """Open and verify the accounts overview."""
    accounts_page = AccountsOverviewPage(browser_page, BASE_URL)
    accounts_page.open()
