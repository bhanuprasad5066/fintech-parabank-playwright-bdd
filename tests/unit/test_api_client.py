"""Unit tests for the ParaBank API client."""

from unittest.mock import Mock

import pytest
import requests

from api import APIClient, APIClientError


@pytest.fixture
def mock_session() -> Mock:
    """Provide a mocked requests session."""
    session = Mock()
    session.headers = {}
    return session


@pytest.fixture
def api_client(mock_session: Mock) -> APIClient:
    """Create an API client using a mocked session."""
    return APIClient(
        base_url="https://example.com/api",
        timeout=5.0,
        session=mock_session,
    )


def test_get_request_success(
    api_client: APIClient,
    mock_session: Mock,
) -> None:
    """A successful GET request returns its response."""
    expected_response = Mock()
    expected_response.status_code = 200
    mock_session.request.return_value = expected_response

    response = api_client.get("/customers/123")

    assert response is expected_response
    mock_session.request.assert_called_once_with(
        method="GET",
        url="https://example.com/api/customers/123",
        timeout=5.0,
    )
    expected_response.raise_for_status.assert_called_once()


def test_post_request_success(
    api_client: APIClient,
    mock_session: Mock,
) -> None:
    """A successful POST request returns its response."""
    expected_response = Mock()
    expected_response.status_code = 201
    mock_session.request.return_value = expected_response

    response = api_client.post(
        "/customers",
        json={"firstName": "Test"},
    )

    assert response is expected_response
    mock_session.request.assert_called_once_with(
        method="POST",
        url="https://example.com/api/customers",
        json={"firstName": "Test"},
        timeout=5.0,
    )


def test_request_timeout(
    api_client: APIClient,
    mock_session: Mock,
) -> None:
    """A timeout is translated into APIClientError."""
    mock_session.request.side_effect = requests.Timeout

    with pytest.raises(APIClientError, match="timed out"):
        api_client.get("/customers/123")


def test_connection_error(
    api_client: APIClient,
    mock_session: Mock,
) -> None:
    """A connection failure is translated into APIClientError."""
    mock_session.request.side_effect = requests.ConnectionError

    with pytest.raises(APIClientError, match="Unable to connect"):
        api_client.get("/customers/123")


def test_http_error(
    api_client: APIClient,
    mock_session: Mock,
) -> None:
    """An HTTP error is translated into APIClientError."""
    response = Mock()
    response.status_code = 404

    http_error = requests.HTTPError(response=response)
    mock_session.request.return_value = response
    response.raise_for_status.side_effect = http_error

    with pytest.raises(APIClientError, match="HTTP status 404"):
        api_client.get("/customers/999")


def test_empty_base_url_rejected() -> None:
    """An empty base URL is rejected."""
    with pytest.raises(ValueError, match="base URL"):
        APIClient(base_url=" ")


def test_invalid_timeout_rejected() -> None:
    """A non-positive timeout is rejected."""
    with pytest.raises(ValueError, match="timeout"):
        APIClient(
            base_url="https://example.com/api",
            timeout=0,
        )


def test_empty_endpoint_rejected(api_client: APIClient) -> None:
    """An empty endpoint is rejected."""
    with pytest.raises(ValueError, match="endpoint"):
        api_client.get(" ")


def test_context_manager_closes_session(
    mock_session: Mock,
) -> None:
    """Leaving the context manager closes the session."""
    with APIClient(
        base_url="https://example.com/api",
        session=mock_session,
    ):
        pass

    mock_session.close.assert_called_once()
