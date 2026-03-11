"""Tests for the main ZevPay class."""

import pytest
from zevpay import ZevPay
from zevpay.exceptions import AuthenticationError
from zevpay.resources import (
    Checkout, Transfers, Invoices, StaticPayId,
    DynamicPayId, VirtualAccounts, Wallet,
)


def test_constructor_with_valid_key():
    client = ZevPay("sk_test_abc123")
    assert isinstance(client.checkout, Checkout)
    assert isinstance(client.transfers, Transfers)
    assert isinstance(client.invoices, Invoices)
    assert isinstance(client.static_payid, StaticPayId)
    assert isinstance(client.dynamic_payid, DynamicPayId)
    assert isinstance(client.virtual_accounts, VirtualAccounts)
    assert isinstance(client.wallet, Wallet)
    client.close()


def test_constructor_with_live_key():
    client = ZevPay("sk_live_abc123")
    assert isinstance(client.checkout, Checkout)
    client.close()


def test_constructor_rejects_public_key():
    with pytest.raises(AuthenticationError, match="Invalid API key"):
        ZevPay("pk_test_abc123")


def test_constructor_rejects_empty_key():
    with pytest.raises(AuthenticationError):
        ZevPay("")


def test_constructor_rejects_random_key():
    with pytest.raises(AuthenticationError):
        ZevPay("random_key_123")


def test_context_manager():
    with ZevPay("sk_test_abc123") as client:
        assert isinstance(client.checkout, Checkout)
