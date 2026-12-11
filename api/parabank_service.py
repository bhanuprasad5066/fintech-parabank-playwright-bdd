"""Banking operations exposed through the ParaBank REST API."""

from __future__ import annotations

from typing import Any

from api.api_client import APIClient, APIClientError


class ParaBankService:
    """Provides high-level ParaBank customer and account operations."""

    def __init__(self, client: APIClient) -> None:
        self.client = client

    @staticmethod
    def _validate_id(identifier: int, field_name: str) -> None:
        """Validate customer and account identifiers."""
        if isinstance(identifier, bool) or identifier <= 0:
            raise ValueError(f"{field_name} must be a positive integer")

    def _get_json(self, endpoint: str) -> Any:
        """Execute a GET request and return its JSON response."""
        response = self.client.get(endpoint)

        try:
            return response.json()
        except ValueError as exc:
            raise APIClientError("API returned an invalid JSON response") from exc

    def get_customer(self, customer_id: int) -> dict[str, Any]:
        """Retrieve customer details by customer ID."""
        self._validate_id(customer_id, "Customer ID")

        data = self._get_json(f"customers/{customer_id}")

        if not isinstance(data, dict):
            raise APIClientError("Customer API returned an unexpected response format")

        return data

    def get_customer_accounts(
        self,
        customer_id: int,
    ) -> list[dict[str, Any]]:
        """Retrieve all accounts belonging to a customer."""
        self._validate_id(customer_id, "Customer ID")

        data = self._get_json(f"customers/{customer_id}/accounts")

        if not isinstance(data, list):
            raise APIClientError("Customer accounts API returned an unexpected response format")

        if not all(isinstance(account, dict) for account in data):
            raise APIClientError("Customer accounts API returned invalid account records")

        return data

    def get_account(self, account_id: int) -> dict[str, Any]:
        """Retrieve account details by account ID."""
        self._validate_id(account_id, "Account ID")

        data = self._get_json(f"accounts/{account_id}")

        if not isinstance(data, dict):
            raise APIClientError("Account API returned an unexpected response format")

        return data

    def get_account_transactions(
        self,
        account_id: int,
    ) -> list[dict[str, Any]]:
        """Retrieve transactions belonging to an account."""
        self._validate_id(account_id, "Account ID")

        data = self._get_json(f"accounts/{account_id}/transactions")

        if not isinstance(data, list):
            raise APIClientError("Account transactions API returned an unexpected response format")

        if not all(isinstance(transaction, dict) for transaction in data):
            raise APIClientError("Account transactions API returned invalid transaction records")

        return data

    def login(
        self,
        username: str,
        password: str,
    ) -> dict[str, Any]:
        """Authenticate a customer and retrieve their customer details."""

        if not username.strip():
            raise ValueError("Username cannot be empty")

        if not password.strip():
            raise ValueError("Password cannot be empty")

        data = self._get_json(f"login/{username}/{password}")

        if not isinstance(data, dict):
            raise APIClientError("Login API returned an unexpected response format")

        return data
