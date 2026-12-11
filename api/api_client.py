"""Reusable HTTP client for ParaBank REST API interactions."""

from __future__ import annotations

from typing import Any

import requests
from requests import Response, Session

from core.logger import get_logger

logger = get_logger("parabank.api")


class APIClientError(Exception):
    """Raised when an API request fails."""


class APIClient:
    """Reusable HTTP client with timeout and response validation."""

    def __init__(
        self,
        base_url: str,
        timeout: float = 10.0,
        session: Session | None = None,
    ) -> None:
        if not base_url.strip():
            raise ValueError("API base URL cannot be empty")

        if timeout <= 0:
            raise ValueError("API timeout must be greater than zero")

        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = session or requests.Session()

        self.session.headers.update(
            {
                "Accept": "application/json",
                "Content-Type": "application/json",
            }
        )

    def request(
        self,
        method: str,
        endpoint: str,
        **kwargs: Any,
    ) -> Response:
        """Execute an HTTP request and validate its response."""

        if not endpoint.strip():
            raise ValueError("API endpoint cannot be empty")

        url = f"{self.base_url}/{endpoint.lstrip('/')}"

        kwargs.setdefault("timeout", self.timeout)

        try:
            response = self.session.request(
                method=method.upper(),
                url=url,
                **kwargs,
            )

            response.raise_for_status()

            # Do not log endpoint or URL: login paths can contain credentials.
            logger.info(
                "API request successful: %s | Status: %s",
                method.upper(),
                response.status_code,
            )

            return response

        except requests.Timeout as exc:
            logger.error("API request timed out: %s", method.upper())
            raise APIClientError("API request timed out") from exc

        except requests.ConnectionError as exc:
            logger.error("API connection failed: %s", method.upper())
            raise APIClientError("Unable to connect to API") from exc

        except requests.HTTPError as exc:
            status_code = exc.response.status_code if exc.response is not None else "unknown"

            logger.error(
                "API returned HTTP error: %s | Status: %s",
                method.upper(),
                status_code,
            )

            raise APIClientError(f"API returned HTTP status {status_code}") from exc

        except requests.RequestException as exc:
            logger.error("API request failed: %s", method.upper())
            raise APIClientError("API request failed") from exc

    def get(
        self,
        endpoint: str,
        **kwargs: Any,
    ) -> Response:
        """Execute a GET request."""
        return self.request("GET", endpoint, **kwargs)

    def post(
        self,
        endpoint: str,
        **kwargs: Any,
    ) -> Response:
        """Execute a POST request."""
        return self.request("POST", endpoint, **kwargs)

    def close(self) -> None:
        """Close the underlying HTTP session."""
        self.session.close()

    def __enter__(self) -> APIClient:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: object | None,
    ) -> None:
        """Close the session when leaving a context manager."""
        self.close()
