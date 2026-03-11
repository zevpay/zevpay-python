"""Tests for resource classes."""

from unittest.mock import MagicMock
import pytest
from zevpay.resources import (
    Checkout, Transfers, Invoices, StaticPayId,
    DynamicPayId, VirtualAccounts, Wallet,
)


@pytest.fixture
def mock_client():
    return MagicMock()


class TestCheckout:
    def test_initialize(self, mock_client):
        mock_client.request.return_value = {"session_id": "ses_abc", "checkout_url": "https://..."}
        checkout = Checkout(mock_client)
        result = checkout.initialize(amount=500000, email="test@example.com")
        mock_client.request.assert_called_once_with(
            "POST", "/v1/checkout/session/initialize",
            json={"amount": 500000, "email": "test@example.com"},
        )
        assert result["session_id"] == "ses_abc"

    def test_verify(self, mock_client):
        mock_client.request.return_value = {"status": "completed"}
        checkout = Checkout(mock_client)
        result = checkout.verify("ses_abc")
        mock_client.request.assert_called_once_with("GET", "/v1/checkout/session/ses_abc/verify")
        assert result["status"] == "completed"

    def test_get(self, mock_client):
        mock_client.request.return_value = {"session_id": "ses_abc"}
        checkout = Checkout(mock_client)
        result = checkout.get("ses_abc")
        mock_client.request.assert_called_once_with("GET", "/v1/checkout/session/ses_abc")
        assert result["session_id"] == "ses_abc"

    def test_select_payment_method(self, mock_client):
        mock_client.request.return_value = {"payment_type": "bank_transfer"}
        checkout = Checkout(mock_client)
        result = checkout.select_payment_method("ses_abc", payment_type="bank_transfer")
        mock_client.request.assert_called_once_with(
            "POST", "/v1/checkout/session/ses_abc/payment-method",
            json={"payment_type": "bank_transfer"},
        )


class TestTransfers:
    def test_create(self, mock_client):
        mock_client.request.return_value = {"reference": "TXN-123", "status": "pending"}
        transfers = Transfers(mock_client)
        result = transfers.create(type="bank_transfer", amount=1000000, account_number="0123456789", bank_code="044")
        mock_client.request.assert_called_once_with(
            "POST", "/v1/checkout/transfer",
            json={"type": "bank_transfer", "amount": 1000000, "account_number": "0123456789", "bank_code": "044"},
        )
        assert result["reference"] == "TXN-123"

    def test_list(self, mock_client):
        mock_client.request.return_value = {"items": [], "total": 0}
        transfers = Transfers(mock_client)
        result = transfers.list(page=1, status="completed")
        mock_client.request.assert_called_once_with(
            "GET", "/v1/checkout/transfer",
            params={"page": 1, "status": "completed"},
        )

    def test_verify(self, mock_client):
        mock_client.request.return_value = {"status": "completed"}
        transfers = Transfers(mock_client)
        result = transfers.verify("TXN-123")
        mock_client.request.assert_called_once_with("GET", "/v1/checkout/transfer/TXN-123/verify")

    def test_list_banks(self, mock_client):
        mock_client.request.return_value = [{"code": "044", "name": "Access Bank"}]
        transfers = Transfers(mock_client)
        result = transfers.list_banks()
        mock_client.request.assert_called_once_with("GET", "/v1/checkout/transfer/banks")
        assert result[0]["code"] == "044"

    def test_resolve_account(self, mock_client):
        mock_client.request.return_value = {"account_name": "JOHN DOE"}
        transfers = Transfers(mock_client)
        result = transfers.resolve_account(account_number="0123456789", bank_code="044")
        assert result["account_name"] == "JOHN DOE"

    def test_get_balance(self, mock_client):
        mock_client.request.return_value = {"available_balance": 5000000}
        transfers = Transfers(mock_client)
        result = transfers.get_balance()
        assert result["available_balance"] == 5000000


class TestInvoices:
    def test_create(self, mock_client):
        mock_client.request.return_value = {"public_id": "inv_abc", "status": "draft"}
        invoices = Invoices(mock_client)
        result = invoices.create(customer_name="Jane", customer_email="jane@example.com")
        assert result["public_id"] == "inv_abc"

    def test_send(self, mock_client):
        mock_client.request.return_value = {"status": "sent"}
        invoices = Invoices(mock_client)
        result = invoices.send("inv_abc")
        mock_client.request.assert_called_once_with("POST", "/v1/checkout/invoice/inv_abc/send")

    def test_cancel(self, mock_client):
        mock_client.request.return_value = {"status": "cancelled"}
        invoices = Invoices(mock_client)
        result = invoices.cancel("inv_abc")
        mock_client.request.assert_called_once_with("POST", "/v1/checkout/invoice/inv_abc/cancel")


class TestStaticPayId:
    def test_create(self, mock_client):
        mock_client.request.return_value = {"id": "spid_abc"}
        spid = StaticPayId(mock_client)
        result = spid.create(pay_id="mystore", name="My Store")
        assert result["id"] == "spid_abc"

    def test_deactivate(self, mock_client):
        mock_client.request.return_value = {"status": "inactive"}
        spid = StaticPayId(mock_client)
        result = spid.deactivate("spid_abc")
        mock_client.request.assert_called_once_with("POST", "/v1/checkout/static-payid/spid_abc/deactivate")


class TestDynamicPayId:
    def test_create(self, mock_client):
        mock_client.request.return_value = {"id": "dpid_abc", "full_pay_id": "test.dpay"}
        dpid = DynamicPayId(mock_client)
        result = dpid.create(amount=1000000, name="Donation")
        assert result["id"] == "dpid_abc"

    def test_deactivate(self, mock_client):
        mock_client.request.return_value = {"status": "inactive"}
        dpid = DynamicPayId(mock_client)
        dpid.deactivate("dpid_abc")
        mock_client.request.assert_called_once_with("POST", "/v1/checkout/dynamic-payid/dpid_abc/deactivate")


class TestVirtualAccounts:
    def test_create(self, mock_client):
        mock_client.request.return_value = {"account_number": "1234567890"}
        va = VirtualAccounts(mock_client)
        result = va.create(amount=1000000)
        assert result["account_number"] == "1234567890"

    def test_list(self, mock_client):
        mock_client.request.return_value = {"items": []}
        va = VirtualAccounts(mock_client)
        va.list(status="pending")
        mock_client.request.assert_called_once_with("GET", "/v1/checkout/virtual-account", params={"status": "pending"})


class TestWallet:
    def test_get(self, mock_client):
        mock_client.request.return_value = {"pay_id": "mystore"}
        wallet = Wallet(mock_client)
        result = wallet.get()
        assert result["pay_id"] == "mystore"

    def test_add_member(self, mock_client):
        mock_client.request.return_value = {"pay_id": "johndoe"}
        wallet = Wallet(mock_client)
        result = wallet.add_member(pay_id="johndoe")
        assert result["pay_id"] == "johndoe"

    def test_remove_member(self, mock_client):
        mock_client.request.return_value = {}
        wallet = Wallet(mock_client)
        wallet.remove_member("johndoe")
        mock_client.request.assert_called_once_with("DELETE", "/v1/checkout/wallet/members/johndoe")
