"""Checkout session resource."""

from typing import Any, Dict

from .._client import HttpClient


class Checkout:
    def __init__(self, client: HttpClient):
        self._client = client

    def initialize(self, **params: Any) -> Dict[str, Any]:
        """Initialize a checkout session."""
        return self._client.request("POST", "/v1/checkout/session/initialize", json=params)

    def select_payment_method(self, session_id: str, **params: Any) -> Dict[str, Any]:
        """Select a payment method for a session."""
        return self._client.request("POST", f"/v1/checkout/session/{session_id}/payment-method", json=params)

    def verify(self, session_id: str) -> Dict[str, Any]:
        """Verify a checkout session payment."""
        return self._client.request("GET", f"/v1/checkout/session/{session_id}/verify")

    def get(self, session_id: str) -> Dict[str, Any]:
        """Get checkout session details."""
        return self._client.request("GET", f"/v1/checkout/session/{session_id}")
