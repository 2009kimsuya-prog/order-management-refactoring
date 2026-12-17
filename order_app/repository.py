import json
from pathlib import Path

from .models import Order


class JsonOrderRepository:
    def __init__(self, file_path: str | Path = "orders.json") -> None:
        self.file_path = Path(file_path)

    def list_all(self) -> list[Order]:
        if not self.file_path.exists():
            return []
        with self.file_path.open("r", encoding="utf-8") as file:
            raw_orders = json.load(file)
        if not isinstance(raw_orders, list):
            raise ValueError("Orders file must contain a JSON list")
        return [Order.from_dict(item) for item in raw_orders]

    def save_all(self, orders: list[Order]) -> None:
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        with self.file_path.open("w", encoding="utf-8") as file:
            json.dump([order.to_dict() for order in orders], file, ensure_ascii=False, indent=2)

    def add(self, order: Order) -> None:
        orders = self.list_all()
        orders.append(order)
        self.save_all(orders)

    def get(self, order_id: str) -> Order | None:
        return next((order for order in self.list_all() if order.id == order_id), None)

    def update(self, updated_order: Order) -> None:
        orders = self.list_all()
        for index, order in enumerate(orders):
            if order.id == updated_order.id:
                orders[index] = updated_order
                self.save_all(orders)
                return
        raise ValueError("Order not found")
