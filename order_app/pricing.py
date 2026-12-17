from collections.abc import Sequence

from .models import OrderItem

TAX_RATE = 0.12
DISCOUNTS: dict[int, float] = {0: 0.0, 5: 0.05, 10: 0.10, 15: 0.15, 20: 0.20}


def calculate_subtotal(items: Sequence[OrderItem]) -> float:
    if not items:
        raise ValueError("An order must contain at least one item")
    return round(sum(item.price * item.quantity for item in items), 2)


def apply_discount(subtotal: float, discount_percent: int) -> float:
    if discount_percent not in DISCOUNTS:
        raise ValueError("Unsupported discount")
    return round(subtotal * (1 - DISCOUNTS[discount_percent]), 2)


def calculate_total(
    items: Sequence[OrderItem], discount_percent: int
) -> tuple[float, float, float]:
    subtotal_before_discount = calculate_subtotal(items)
    discounted = apply_discount(subtotal_before_discount, discount_percent)
    if discounted >= 1000:
        discounted *= 0.97
    elif discounted >= 500:
        discounted *= 0.99
    tax = round(discounted * TAX_RATE, 2)
    return round(discounted, 2), tax, round(discounted + tax, 2)
