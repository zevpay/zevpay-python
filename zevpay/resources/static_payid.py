"""Static PayID resource."""

from typing import Any, Dict

from .._client import HttpClient


class StaticPayId:
    def __init__(self, client: HttpClient):
        self._client = client

    def create(self, **params: Any) -> Dict[str, Any]:
        """Create a static PayID."""
        return self._client.request("POST", "/v1/checkout/static-payid", json=params)

    def list(self, **params: Any) -> Dict[str, Any]:
        """List static PayIDs."""
        return self._client.request("GET", "/v1/checkout/static-payid", params=params)

    def get(self, id: str) -> Dict[str, Any]:
        """Get a static PayID."""
        return self._client.request("GET", f"/v1/checkout/static-payid/{id}")

    def update(self, id: str, **params: Any) -> Dict[str, Any]:
        """Update a static PayID."""
        return self._client.request("PUT", f"/v1/checkout/static-payid/{id}", json=params)

    def deactivate(self, id: str) -> Dict[str, Any]:
        """Deactivate a static PayID."""
        return self._client.request("POST", f"/v1/checkout/static-payid/{id}/deactivate")

    def reactivate(self, id: str) -> Dict[str, Any]:
        """Reactivate a static PayID."""
        return self._client.request("POST", f"/v1/checkout/static-payid/{id}/reactivate")
