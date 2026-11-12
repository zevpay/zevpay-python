"""Transfers resource."""

from typing import Any, Dict, List, Optional
from urllib.parse import quote

from .._client import HttpClient


class Transfers:
    def __init__(self, client: HttpClient):
        self._client = client

    def create(self, **params: Any) -> Dict[str, Any]:
        """Create a transfer."""
        return self._client.request("POST", "/v1/checkout/transfer", json=params)

    def list(self, **params: Any) -> Dict[str, Any]:
        """List transfers."""
        return self._client.request("GET", "/v1/checkout/transfer", params=params)

    def get(self, reference: str) -> Dict[str, Any]:
        """Get a transfer by reference."""
        return self._client.request("GET", f"/v1/checkout/transfer/{reference}")

    def verify(self, reference: str) -> Dict[str, Any]:
        """Verify a transfer by reference."""
        return self._client.request("GET", f"/v1/checkout/transfer/{quote(reference, safe='')}/verify")

    def list_banks(self) -> List[Dict[str, Any]]:
        """List available banks."""
        return self._client.request("GET", "/v1/checkout/transfer/banks")

    def resolve_account(self, **params: Any) -> Dict[str, Any]:
        """Resolve a bank account."""
        return self._client.request("POST", "/v1/checkout/transfer/banks/resolve", json=params)

    def calculate_charges(self, **params: Any) -> Dict[str, Any]:
        """Calculate transfer charges."""
        return self._client.request("POST", "/v1/checkout/transfer/charges", json=params)

    def get_balance(self) -> Dict[str, Any]:
        """Get wallet balance."""
        return self._client.request("GET", "/v1/checkout/transfer/balance")
