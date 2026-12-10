"""Register a unique customer through the ParaBank UI."""

from playwright.sync_api import Page

from pages.home_page import HomePage
from pages.registration_page import RegistrationPage
from test_data.customer_factory import CustomerDataFactory, CustomerRegistrationData


class CustomerSeeder:
    def __init__(self, base_url: str) -> None:
        self.base_url = base_url.rstrip("/")

    def seed(self, page: Page) -> CustomerRegistrationData:
        customer = CustomerDataFactory().create_customer()
        home = HomePage(page, self.base_url)
        home.open()
        home.open_registration()
        registration = RegistrationPage(page, self.base_url)
        registration.register(customer)
        registration.assert_registration_succeeded(customer)
        return customer
