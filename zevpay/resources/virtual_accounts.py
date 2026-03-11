"""Virtual accounts resource."""

from typing import Any, Dict

from .._client import HttpClient


class VirtualAccounts:
    def __init__(self, client: HttpClient):
        self._client = client

    def create(self, **params: Any) -> Dict[str, Any]:
        """Create a virtual account."""
        return self._client.request("POST", "/v1/checkout/virtual-account", json=params)

    def list(self, **params: Any) -> Dict[str, Any]:
        """List virtual accounts."""
        return self._client.request("GET", "/v1/checkout/virtual-account", params=params)

    def get(self, public_id: str) -> Dict[str, Any]:
        """Get a virtual account."""
        return self._client.request("GET", f"/v1/checkout/virtual-account/{public_id}")
