"""HTTP client wrapping httpx with auth, retries, and error mapping."""

import time
from typing import Any, Dict, Optional

import httpx

from ._version import VERSION
from .exceptions import (
    ApiError,
    AuthenticationError,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    RateLimitError,
    ValidationError,
    ZevPayError,
)

DEFAULT_BASE_URL = "https://api.zevpaycheckout.com"
DEFAULT_TIMEOUT = 30
DEFAULT_MAX_RETRIES = 2


class HttpClient:
    def __init__(
        self,
        secret_key: str,
        base_url: str = DEFAULT_BASE_URL,
        timeout: int = DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
    ):
        self._base_url = base_url.rstrip("/")
        self._max_retries = max_retries
        self._client = httpx.Client(
            timeout=timeout,
            headers={
                "Authorization": f"Bearer {secret_key}",
                "Content-Type": "application/json",
                "Accept": "application/json",
                "User-Agent": f"zevpay-python/{VERSION}",
            },
        )

    def request(
        self,
        method: str,
        path: str,
        json: Optional[Dict[str, Any]] = None,
        params: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        url = self._base_url + path
        last_error: Optional[Exception] = None

        for attempt in range(self._max_retries + 1):
            try:
                response = self._client.request(
                    method,
                    url,
                    json=json,
                    params=params,
                )
            except httpx.ConnectError as e:
                last_error = e
                if attempt < self._max_retries:
                    time.sleep(2**attempt)
                    continue
                raise ApiError(
                    f"Connection error: {e}", 0, "CONNECTION_ERROR"
                ) from e

            status = response.status_code

            if 200 <= status < 300:
                data = response.json()
                return data.get("data", data)

            # Don't retry on client errors (4xx)
            if 400 <= status < 500:
                self._raise_for_status(status, response)

            # Retry on server errors (5xx)
            if status >= 500 and attempt < self._max_retries:
                last_error = ApiError(f"Server error: {status}", status)
                time.sleep(2**attempt)
                continue

            self._raise_for_status(status, response)

        # Shouldn't reach here, but just in case
        if last_error:
            raise last_error
        raise ApiError("Request failed after retries")

    def _raise_for_status(self, status: int, response: httpx.Response) -> None:
        try:
            data = response.json()
        except Exception:
            data = {}

        error = data.get("error", data)
        message = error.get("message", "Unknown error") if isinstance(error, dict) else str(error)
        code = error.get("code", "UNKNOWN_ERROR") if isinstance(error, dict) else "UNKNOWN_ERROR"
        details = error.get("details") if isinstance(error, dict) else None

        error_map = {
            400: lambda: ValidationError(message, code, details),
            401: lambda: AuthenticationError(message, code),
            403: lambda: ForbiddenError(message, code),
            404: lambda: NotFoundError(message, code),
            409: lambda: ConflictError(message, code),
            429: lambda: RateLimitError(
                message,
                code,
                int(response.headers.get("Retry-After", 0)) or None,
            ),
        }

        factory = error_map.get(status)
        if factory:
            raise factory()
        raise ApiError(message, status, code)

    def close(self) -> None:
        self._client.close()
