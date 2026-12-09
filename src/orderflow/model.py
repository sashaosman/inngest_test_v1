from dataclasses import dataclass, field


@dataclass
class Order:
    order_id: str
    customer_id: str
    items: list[str]
    total_cents: int


@dataclass
class OrderResult:
    order_id: str
    status: str
    steps: list[str] = field(default_factory=list)
    detail: str = ""
