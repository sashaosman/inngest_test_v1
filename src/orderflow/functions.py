import dataclasses

import inngest

from .model import Order
from .steps import PaymentDeclined, charge_card, reserve_inventory, schedule_shipping, validate_order

client = inngest.Inngest(app_id="orderflow-v1")


@client.create_function(
    fn_id="process-order",
    trigger=inngest.TriggerEvent(event="shop/order.placed"),
)
async def process_order(ctx: inngest.Context) -> dict:
    order = Order(**ctx.event.data["order"])
    steps_log: list[str] = []

    steps_log.append(await ctx.step.run("validate", lambda: validate_order(order)))
    try:
        steps_log.append(await ctx.step.run("charge", lambda: charge_card(order)))
    except PaymentDeclined:
        return {
            "order_id": order.order_id,
            "status": "payment_failed",
            "steps": steps_log,
            "detail": "charge failed, nothing reserved or shipped",
        }
    steps_log.append(await ctx.step.run("reserve", lambda: reserve_inventory(order)))
    steps_log.append(await ctx.step.run("ship", lambda: schedule_shipping(order)))
    return {"order_id": order.order_id, "status": "completed", "steps": steps_log, "detail": ""}


FUNCTIONS = [process_order]
