import pytest

from order_app.models import OrderItem
from order_app.pricing import apply_discount, calculate_subtotal, calculate_total


def test_calculate_subtotal_for_multiple_items() -> None:
    items = [OrderItem("Pen", 2.5, 2), OrderItem("Book", 10, 1)]
    assert calculate_subtotal(items) == 15.0


def test_empty_order_is_rejected() -> None:
    with pytest.raises(ValueError, match="at least one item"):
        calculate_subtotal([])


@pytest.mark.parametrize(("discount", "expected"), [(0, 100.0), (10, 90.0), (20, 80.0)])
def test_discount_options(discount: int, expected: float) -> None:
    assert apply_discount(100, discount) == expected


def test_unsupported_discount_is_rejected() -> None:
    with pytest.raises(ValueError, match="Unsupported discount"):
        apply_discount(100, 7)


def test_total_includes_tax() -> None:
    subtotal, tax, total = calculate_total([OrderItem("Cable", 100, 1)], 0)
    assert subtotal == 100
    assert tax == 12
    assert total == 112


def test_bulk_discount_threshold() -> None:
    subtotal, _, _ = calculate_total([OrderItem("Desk", 1000, 1)], 0)
    assert subtotal == 970
