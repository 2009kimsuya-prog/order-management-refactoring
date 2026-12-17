import pytest

from order_app.models import OrderItem
from order_app.repository import JsonOrderRepository
from order_app.service import OrderService


def make_service(tmp_path):
    return OrderService(JsonOrderRepository(tmp_path / "orders.json"))


def test_create_and_retrieve_order(tmp_path) -> None:
    service = make_service(tmp_path)
    created = service.create_order("Alex", [OrderItem("Mouse", 25, 2)])
    loaded = service.get_order(created.id)
    assert loaded is not None
    assert loaded.customer == "Alex"
    assert loaded.total == 56.0


def test_blank_customer_is_rejected(tmp_path) -> None:
    service = make_service(tmp_path)
    with pytest.raises(ValueError, match="Customer"):
        service.create_order("  ", [OrderItem("Mouse", 25, 1)])


def test_status_can_be_updated(tmp_path) -> None:
    service = make_service(tmp_path)
    order = service.create_order("Alex", [OrderItem("Mouse", 25, 1)])
    updated = service.update_status(order.id, "paid")
    assert updated.status == "paid"


def test_invalid_status_is_rejected(tmp_path) -> None:
    service = make_service(tmp_path)
    order = service.create_order("Alex", [OrderItem("Mouse", 25, 1)])
    with pytest.raises(ValueError, match="Unsupported status"):
        service.update_status(order.id, "unknown")


def test_missing_order_is_rejected(tmp_path) -> None:
    service = make_service(tmp_path)
    with pytest.raises(ValueError, match="not found"):
        service.update_status("missing", "paid")
