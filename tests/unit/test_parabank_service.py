"""Unit tests for the ParaBank banking service."""

from unittest.mock import Mock

import pytest

from api import APIClient, APIClientError, ParaBankService


@pytest.fixture
def mock_client() -> Mock:
    """Provide a mocked API client."""
    return Mock(spec=APIClient)


@pytest.fixture
def service(mock_client: Mock) -> ParaBankService:
    """Create a ParaBank service with a mocked client."""
    return ParaBankService(client=mock_client)


def mock_json_response(data: object) -> Mock:
    """Create a mocked response containing JSON data."""
    response = Mock()
    response.json.return_value = data
    return response


def test_get_customer(
    service: ParaBankService,
    mock_client: Mock,
) -> None:
    expected = {
        "id": 123,
        "firstName": "John",
        "lastName": "Smith",
    }
    mock_client.get.return_value = mock_json_response(expected)

    result = service.get_customer(123)

    assert result == expected
    mock_client.get.assert_called_once_with("customers/123")


def test_get_customer_accounts(
    service: ParaBankService,
    mock_client: Mock,
) -> None:
    expected = [
        {"id": 1001, "type": "CHECKING"},
        {"id": 1002, "type": "SAVINGS"},
    ]
    mock_client.get.return_value = mock_json_response(expected)

    result = service.get_customer_accounts(123)

    assert result == expected
    mock_client.get.assert_called_once_with("customers/123/accounts")


def test_get_account(
    service: ParaBankService,
    mock_client: Mock,
) -> None:
    expected = {
        "id": 1001,
        "customerId": 123,
        "balance": 500.00,
    }
    mock_client.get.return_value = mock_json_response(expected)

    result = service.get_account(1001)

    assert result == expected
    mock_client.get.assert_called_once_with("accounts/1001")


def test_get_account_transactions(
    service: ParaBankService,
    mock_client: Mock,
) -> None:
    expected = [
        {"id": 1, "amount": 100.00},
        {"id": 2, "amount": -25.00},
    ]
    mock_client.get.return_value = mock_json_response(expected)

    result = service.get_account_transactions(1001)

    assert result == expected
    mock_client.get.assert_called_once_with("accounts/1001/transactions")


@pytest.mark.parametrize("customer_id", [0, -1, True])
def test_invalid_customer_id_rejected(
    service: ParaBankService,
    customer_id: int,
) -> None:
    with pytest.raises(ValueError, match="Customer ID"):
        service.get_customer(customer_id)


@pytest.mark.parametrize("account_id", [0, -1, True])
def test_invalid_account_id_rejected(
    service: ParaBankService,
    account_id: int,
) -> None:
    with pytest.raises(ValueError, match="Account ID"):
        service.get_account(account_id)


def test_invalid_json_response(
    service: ParaBankService,
    mock_client: Mock,
) -> None:
    response = Mock()
    response.json.side_effect = ValueError("Invalid JSON")
    mock_client.get.return_value = response

    with pytest.raises(APIClientError, match="invalid JSON"):
        service.get_customer(123)


def test_unexpected_customer_response(
    service: ParaBankService,
    mock_client: Mock,
) -> None:
    mock_client.get.return_value = mock_json_response([])

    with pytest.raises(APIClientError, match="unexpected response"):
        service.get_customer(123)


def test_unexpected_accounts_response(
    service: ParaBankService,
    mock_client: Mock,
) -> None:
    mock_client.get.return_value = mock_json_response({"id": 1001})

    with pytest.raises(APIClientError, match="unexpected response"):
        service.get_customer_accounts(123)


def test_invalid_account_records(
    service: ParaBankService,
    mock_client: Mock,
) -> None:
    mock_client.get.return_value = mock_json_response([{"id": 1001}, "invalid-record"])

    with pytest.raises(APIClientError, match="invalid account records"):
        service.get_customer_accounts(123)
