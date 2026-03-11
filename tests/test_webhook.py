"""Tests for webhook verification."""

import hashlib
import hmac
import json

import pytest
from zevpay.webhook import Webhook
from zevpay.exceptions import ZevPayError


SECRET = "whsec_test_secret_123"


def _sign(payload: str) -> str:
    return hmac.new(SECRET.encode(), payload.encode(), hashlib.sha256).hexdigest()


def test_verify_valid_signature():
    payload = '{"event":"charge.success","data":{"reference":"TXN-123"}}'
    sig = _sign(payload)
    assert Webhook.verify(payload, sig, SECRET) is True


def test_verify_invalid_signature():
    payload = '{"event":"charge.success","data":{"reference":"TXN-123"}}'
    assert Webhook.verify(payload, "invalid", SECRET) is False


def test_verify_tampered_payload():
    payload = '{"event":"charge.success","data":{"reference":"TXN-123"}}'
    sig = _sign(payload)
    tampered = '{"event":"charge.success","data":{"reference":"TXN-FAKE"}}'
    assert Webhook.verify(tampered, sig, SECRET) is False


def test_verify_wrong_secret():
    payload = '{"event":"charge.success","data":{"reference":"TXN-123"}}'
    sig = _sign(payload)
    assert Webhook.verify(payload, sig, "wrong_secret") is False


def test_construct_event_valid():
    payload = '{"event":"charge.success","data":{"reference":"TXN-123","amount":500000}}'
    sig = _sign(payload)
    event = Webhook.construct_event(payload, sig, SECRET)
    assert event["event"] == "charge.success"
    assert event["data"]["reference"] == "TXN-123"
    assert event["data"]["amount"] == 500000


def test_construct_event_invalid_signature():
    with pytest.raises(ZevPayError, match="Invalid webhook signature"):
        Webhook.construct_event('{"event":"test"}', "bad_sig", SECRET)


def test_construct_event_invalid_json():
    payload = "not valid json"
    sig = _sign(payload)
    with pytest.raises(ZevPayError, match="Invalid webhook payload"):
        Webhook.construct_event(payload, sig, SECRET)
