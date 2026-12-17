from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any

@dataclass(frozen=True)
class OrderItem:
    name: str
    price: float
    quantity: int

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("Item name cannot be empty")
        if self.price < 0:
            raise ValueError("Item price cannot be negative")
        if self.quantity <= 0:
            raise ValueError("Item quantity must be positive")

@dataclass
class Order:
    id: str
    customer: str
    items: list[OrderItem]
    discount_percent: int
    subtotal: float
    tax: float
    total: float
    status: str = "new"
    created_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        return data

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Order":
        copied = dict(data)
        copied["items"] = [OrderItem(**item) for item in copied["items"]]
        return cls(**copied)
