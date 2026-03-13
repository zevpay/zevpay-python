"""Invoices resource."""

from typing import Any, Dict

from .._client import HttpClient


class Invoices:
    def __init__(self, client: HttpClient):
        self._client = client

    def create(self, **params: Any) -> Dict[str, Any]:
        """Create an invoice."""
        return self._client.request("POST", "/v1/checkout/invoice", json=params)

    def list(self, **params: Any) -> Dict[str, Any]:
        """List invoices."""
        return self._client.request("GET", "/v1/checkout/invoice", params=params)

    def get(self, public_id: str) -> Dict[str, Any]:
        """Get an invoice by public ID."""
        return self._client.request("GET", f"/v1/checkout/invoice/{public_id}")

    def update(self, public_id: str, **params: Any) -> Dict[str, Any]:
        """Update an invoice."""
        return self._client.request("PATCH", f"/v1/checkout/invoice/{public_id}", json=params)

    def send(self, public_id: str) -> Dict[str, Any]:
        """Send an invoice (draft → sent)."""
        return self._client.request("POST", f"/v1/checkout/invoice/{public_id}/send")

    def cancel(self, public_id: str) -> Dict[str, Any]:
        """Cancel an invoice."""
        return self._client.request("POST", f"/v1/checkout/invoice/{public_id}/cancel")
