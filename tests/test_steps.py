import pytest

from orderflow.model import Order
from orderflow.steps import PaymentDeclined, charge_card, run_order, validate_order


def make_order(customer_id="cust-42"):
    return Order(order_id="order-1", customer_id=customer_id, items=["a", "b"], total_cents=900)


def test_validate_rejects_empty_order():
    with pytest.raises(ValueError):
        validate_order(Order(order_id="o", customer_id="c", items=[], total_cents=1))


def test_charge_declined_customer():
    with pytest.raises(PaymentDeclined):
        charge_card(make_order("cust-declined"))


def test_full_flow_completes():
    result = run_order(make_order())
    assert result.status == "completed"
    assert len(result.steps) == 4


def test_declined_payment_stops_flow():
    result = run_order(make_order("cust-declined"))
    assert result.status == "payment_failed"
    assert len(result.steps) == 1
