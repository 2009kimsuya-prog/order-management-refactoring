from uuid import uuid4

from .models import Order, OrderItem
from .pricing import calculate_total
from .repository import JsonOrderRepository

ALLOWED_STATUSES = {"new", "paid", "shipped", "cancelled", "completed"}


class OrderService:
    def __init__(self, repository: JsonOrderRepository) -> None:
        self.repository = repository

    def create_order(
        self, customer: str, items: list[OrderItem], discount_percent: int = 0
    ) -> Order:
        if not customer.strip():
            raise ValueError("Customer name cannot be empty")
        subtotal, tax, total = calculate_total(items, discount_percent)
        order = Order(
            id=uuid4().hex[:10],
            customer=customer.strip(),
            items=items,
            discount_percent=discount_percent,
            subtotal=subtotal,
            tax=tax,
            total=total,
        )
        self.repository.add(order)
        return order

    def get_order(self, order_id: str) -> Order | None:
        return self.repository.get(order_id)

    def list_orders(self) -> list[Order]:
        return self.repository.list_all()

    def update_status(self, order_id: str, status: str) -> Order:
        if status not in ALLOWED_STATUSES:
            raise ValueError(f"Unsupported status: {status}")
        order = self.repository.get(order_id)
        if order is None:
            raise ValueError("Order not found")
        order.status = status
        self.repository.update(order)
        return order
