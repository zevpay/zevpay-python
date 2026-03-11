"""Webhook signature verification."""

import hashlib
import hmac
import json
from typing import Any, Dict

from .exceptions import ZevPayError


class Webhook:
    """Verify ZevPay webhook signatures."""

    @staticmethod
    def verify(payload: str, signature: str, secret: str) -> bool:
        """Verify a webhook signature.

        Args:
            payload: Raw request body string.
            signature: Value from the x-zevpay-signature header.
            secret: Your webhook secret.

        Returns:
            True if the signature is valid.
        """
        expected = hmac.new(
            secret.encode("utf-8"),
            payload.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()
        return hmac.compare_digest(expected, signature)

    @staticmethod
    def construct_event(payload: str, signature: str, secret: str) -> Dict[str, Any]:
        """Verify the signature and parse the webhook event.

        Args:
            payload: Raw request body string.
            signature: Value from the x-zevpay-signature header.
            secret: Your webhook secret.

        Returns:
            Parsed event data as a dict.

        Raises:
            ZevPayError: If the signature is invalid or payload is malformed.
        """
        if not Webhook.verify(payload, signature, secret):
            raise ZevPayError("Invalid webhook signature", 400, "WEBHOOK_SIGNATURE_INVALID")

        try:
            event = json.loads(payload)
        except json.JSONDecodeError as e:
            raise ZevPayError("Invalid webhook payload", 400, "WEBHOOK_PAYLOAD_INVALID") from e

        if not isinstance(event, dict):
            raise ZevPayError("Invalid webhook payload", 400, "WEBHOOK_PAYLOAD_INVALID")

        return event
