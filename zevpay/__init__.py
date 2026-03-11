"""Official ZevPay Python SDK for the Checkout REST API."""

from ._client import HttpClient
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
from .resources import (
    Checkout,
    DynamicPayId,
    Invoices,
    StaticPayId,
    Transfers,
    VirtualAccounts,
    Wallet,
)
from .webhook import Webhook

__version__ = VERSION
__all__ = [
    "ZevPay",
    "Webhook",
    "ZevPayError",
    "ValidationError",
    "AuthenticationError",
    "ForbiddenError",
    "NotFoundError",
    "ConflictError",
    "RateLimitError",
    "ApiError",
]


class ZevPay:
    """ZevPay Checkout API client.

    Args:
        secret_key: Your secret API key (sk_live_* or sk_test_*).
        base_url: API base URL (default: https://api.zevpaycheckout.com).
        timeout: Request timeout in seconds (default: 30).
        max_retries: Max retries on server errors (default: 2).

    Usage::

        client = ZevPay("sk_test_your_secret_key")
        session = client.checkout.initialize(
            amount=500000,
            email="customer@example.com",
        )
    """

    def __init__(
        self,
        secret_key: str,
        base_url: str = "https://api.zevpaycheckout.com",
        timeout: int = 30,
        max_retries: int = 2,
    ):
        if not secret_key.startswith("sk_"):
            raise AuthenticationError(
                "Invalid API key. Use a secret key (sk_live_* or sk_test_*). "
                "Public keys cannot be used server-side.",
                "INVALID_KEY",
            )

        client = HttpClient(secret_key, base_url, timeout, max_retries)

        self.checkout = Checkout(client)
        self.transfers = Transfers(client)
        self.invoices = Invoices(client)
        self.static_payid = StaticPayId(client)
        self.dynamic_payid = DynamicPayId(client)
        self.virtual_accounts = VirtualAccounts(client)
        self.wallet = Wallet(client)
        self._client = client

    def close(self) -> None:
        """Close the HTTP client."""
        self._client.close()

    def __enter__(self) -> "ZevPay":
        return self

    def __exit__(self, *args: object) -> None:
        self.close()
