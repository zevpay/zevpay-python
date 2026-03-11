# ZevPay Python SDK

Official Python SDK for the [ZevPay Checkout API](https://docs.zevpaycheckout.com).

## Installation

```bash
pip install zevpay
```

## Quick Start

```python
from zevpay import ZevPay

client = ZevPay("sk_test_your_secret_key")

# Initialize a checkout session
session = client.checkout.initialize(
    amount=500000,  # ₦5,000 in kobo
    email="customer@example.com",
    currency="NGN",
)

print(session["checkout_url"])
```

## Usage

### Checkout

```python
# Initialize a session
session = client.checkout.initialize(
    amount=500000,
    email="customer@example.com",
)

# Verify a session
result = client.checkout.verify("ses_abc123")

# Get session details
session = client.checkout.get("ses_abc123")

# Select payment method
client.checkout.select_payment_method("ses_abc123", payment_type="bank_transfer")
```

### Transfers

```python
# Create a transfer
transfer = client.transfers.create(
    type="bank_transfer",
    amount=1000000,
    account_number="0123456789",
    bank_code="044",
)

# Verify a transfer
result = client.transfers.verify("TXN-123")

# List transfers
transfers = client.transfers.list(page=1, status="completed")

# List banks
banks = client.transfers.list_banks()

# Resolve account number
account = client.transfers.resolve_account(
    account_number="0123456789",
    bank_code="044",
)

# Get balance
balance = client.transfers.get_balance()
```

### Invoices

```python
# Create an invoice
invoice = client.invoices.create(
    customer_name="Jane Doe",
    customer_email="jane@example.com",
    amount=250000,
    due_date="2026-04-01",
)

# Send an invoice
client.invoices.send("inv_abc123")

# Cancel an invoice
client.invoices.cancel("inv_abc123")

# List invoices
invoices = client.invoices.list(page=1)

# Get invoice details
invoice = client.invoices.get("inv_abc123")
```

### Static PayID

```python
# Create a static PayID
payid = client.static_payid.create(pay_id="mystore", name="My Store")

# Deactivate
client.static_payid.deactivate("spid_abc123")

# List
payids = client.static_payid.list()
```

### Dynamic PayID

```python
# Create a dynamic PayID
payid = client.dynamic_payid.create(amount=1000000, name="Donation")

# Deactivate
client.dynamic_payid.deactivate("dpid_abc123")

# List
payids = client.dynamic_payid.list()
```

### Virtual Accounts

```python
# Create a virtual account
va = client.virtual_accounts.create(amount=1000000)

# List virtual accounts
accounts = client.virtual_accounts.list(status="pending")
```

### Wallet

```python
# Get wallet details
wallet = client.wallet.get()

# Add a member
client.wallet.add_member(pay_id="johndoe")

# Remove a member
client.wallet.remove_member("johndoe")
```

### Webhook Verification

```python
from zevpay import Webhook

# Verify a webhook signature
is_valid = Webhook.verify(payload, signature, webhook_secret)

# Verify and parse in one step
event = Webhook.construct_event(payload, signature, webhook_secret)
print(event["event"])  # e.g. "charge.success"
print(event["data"])
```

### Context Manager

```python
with ZevPay("sk_test_your_secret_key") as client:
    session = client.checkout.initialize(
        amount=500000,
        email="customer@example.com",
    )
```

## Error Handling

```python
from zevpay import ZevPay, ValidationError, AuthenticationError, NotFoundError

client = ZevPay("sk_test_your_secret_key")

try:
    session = client.checkout.initialize(amount=500000, email="bad-email")
except ValidationError as e:
    print(f"Validation failed: {e.message}")
    print(f"Code: {e.code}")
except AuthenticationError:
    print("Invalid API key")
except NotFoundError:
    print("Resource not found")
```

### Exception Hierarchy

| Exception | HTTP Status | Description |
|---|---|---|
| `ZevPayError` | — | Base exception |
| `ValidationError` | 400 | Invalid request parameters |
| `AuthenticationError` | 401 | Invalid API key |
| `ForbiddenError` | 403 | Insufficient permissions |
| `NotFoundError` | 404 | Resource not found |
| `ConflictError` | 409 | Duplicate or conflict |
| `RateLimitError` | 429 | Too many requests |
| `ApiError` | 500+ | Server error |

## Requirements

- Python 3.8+
- [httpx](https://www.python-httpx.org/) (installed automatically)

## License

MIT
