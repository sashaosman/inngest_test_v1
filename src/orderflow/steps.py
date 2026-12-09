from .model import Order


class PaymentDeclined(Exception):
    pass


def validate_order(order: Order) -> str:
    if not order.items:
        raise ValueError("order has no items")
    if order.total_cents <= 0:
        raise ValueError("order total must be positive")
    return f"validated {order.order_id}: {len(order.items)} items"


def charge_card(order: Order) -> str:
    # Test hook: customer ids ending in "declined" simulate a failed charge.
    if order.customer_id.endswith("declined"):
        raise PaymentDeclined(f"card declined for {order.customer_id}")
    return f"charged {order.total_cents} cents for {order.order_id}"


def reserve_inventory(order: Order) -> str:
    return f"reserved {len(order.items)} items for {order.order_id}"


def schedule_shipping(order: Order) -> str:
    return f"shipping scheduled for {order.order_id}"


def run_order(order: Order):
    """The whole flow as plain calls. The Inngest function wraps each step
    so it gets durability and retries; the logic is identical."""
    from .model import OrderResult

    result = OrderResult(order_id=order.order_id, status="started")
    result.steps.append(validate_order(order))
    try:
        result.steps.append(charge_card(order))
    except PaymentDeclined:
        result.status = "payment_failed"
        result.detail = "charge failed, nothing reserved or shipped"
        return result
    result.steps.append(reserve_inventory(order))
    result.steps.append(schedule_shipping(order))
    result.status = "completed"
    return result
