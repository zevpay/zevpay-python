"""Dynamic PayID resource."""

from typing import Any, Dict

from .._client import HttpClient


class DynamicPayId:
    def __init__(self, client: HttpClient):
        self._client = client

    def create(self, **params: Any) -> Dict[str, Any]:
        """Create a dynamic PayID."""
        return self._client.request("POST", "/v1/checkout/dynamic-payid", json=params)

    def list(self, **params: Any) -> Dict[str, Any]:
        """List dynamic PayIDs."""
        return self._client.request("GET", "/v1/checkout/dynamic-payid", params=params)

    def get(self, id: str) -> Dict[str, Any]:
        """Get a dynamic PayID."""
        return self._client.request("GET", f"/v1/checkout/dynamic-payid/{id}")

    def deactivate(self, id: str) -> Dict[str, Any]:
        """Deactivate a dynamic PayID."""
        return self._client.request("POST", f"/v1/checkout/dynamic-payid/{id}/deactivate")
