"""ParaBank customer-registration page object."""

from playwright.sync_api import expect

from pages.base_page import BasePage
from test_data.customer_factory import CustomerRegistrationData


class RegistrationPage(BasePage):
    FIELD_IDS = {
        "first_name": "customer.firstName",
        "last_name": "customer.lastName",
        "street": "customer.address.street",
        "city": "customer.address.city",
        "state": "customer.address.state",
        "zip_code": "customer.address.zipCode",
        "phone": "customer.phoneNumber",
        "ssn": "customer.ssn",
        "username": "customer.username",
        "password": "customer.password",  # nosec B105
        "confirm_password": "repeatedPassword",  # nosec B105
    }

    def assert_form_visible(self) -> None:
        for field_id in self.FIELD_IDS.values():
            expect(self.page.locator(f"input[id='{field_id}']")).to_be_visible()
        expect(self.page.get_by_role("button", name="Register")).to_be_visible()

    def register(self, customer: CustomerRegistrationData) -> None:
        values = {
            "first_name": customer.first_name,
            "last_name": customer.last_name,
            "street": customer.street,
            "city": customer.city,
            "state": customer.state,
            "zip_code": customer.zip_code,
            "phone": customer.phone,
            "ssn": customer.ssn,
            "username": customer.username,
            "password": customer.password,
            "confirm_password": customer.password,
        }
        self.assert_form_visible()
        for name, value in values.items():
            field_id = self.FIELD_IDS[name]
            self.page.locator(f"input[id='{field_id}']").fill(value)
        self.page.get_by_role("button", name="Register").click()

    def assert_registration_succeeded(self, customer: CustomerRegistrationData) -> None:
        expect(self.locator("#rightPanel")).to_contain_text(
            "Your account was created successfully."
        )
        expect(self.locator("#rightPanel")).to_contain_text(f"Welcome {customer.username}")
        expect(self.locator("#leftPanel")).to_contain_text("Accounts Overview")
