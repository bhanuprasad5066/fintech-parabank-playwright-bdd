"""Unit tests for generated customer registration data."""

from test_data.customer_factory import CustomerDataFactory


def test_customer_factory_generates_required_fields() -> None:
    customer = CustomerDataFactory().create_customer()
    assert customer.first_name
    assert customer.last_name
    assert customer.street
    assert customer.city
    assert customer.state
    assert customer.zip_code
    assert customer.phone
    assert customer.ssn
    assert customer.username.startswith("qa_")
    assert len(customer.password) >= 12


def test_customer_factory_generates_unique_usernames() -> None:
    factory = CustomerDataFactory()
    first = factory.create_customer()
    second = factory.create_customer()
    assert first.username != second.username
