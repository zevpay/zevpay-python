"""Wallet resource."""

from typing import Any, Dict

from .._client import HttpClient


class Wallet:
    def __init__(self, client: HttpClient):
        self._client = client

    def get(self) -> Dict[str, Any]:
        """Get wallet details."""
        return self._client.request("GET", "/v1/checkout/wallet")

    def update(self, **params: Any) -> Dict[str, Any]:
        """Update wallet settings."""
        return self._client.request("PATCH", "/v1/checkout/wallet", json=params)

    def list_members(self, **params: Any) -> Dict[str, Any]:
        """List wallet members."""
        return self._client.request("GET", "/v1/checkout/wallet/members", params=params)

    def add_member(self, **params: Any) -> Dict[str, Any]:
        """Add a wallet member."""
        return self._client.request("POST", "/v1/checkout/wallet/members", json=params)

    def remove_member(self, pay_id: str) -> None:
        """Remove a wallet member."""
        self._client.request("DELETE", f"/v1/checkout/wallet/members/{pay_id}")

    def update_member(self, pay_id: str, **params: Any) -> Dict[str, Any]:
        """Update a wallet member."""
        return self._client.request("PATCH", f"/v1/checkout/wallet/members/{pay_id}", json=params)
