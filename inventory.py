"""Inventory tracking helpers."""


def apply_discount(price, percent_off):
    """Apply a percentage discount to a price. E.g. apply_discount(100, 20) -> 80.0"""
    return price * (1 - percent_off / 100)


def total_value(items):
    """items is a list of (unit_price, quantity) tuples. Returns total inventory value."""
    return sum(price * qty for price, qty in items)


def restock_needed(current_stock, reorder_threshold):
    """Return True if stock has fallen to or below the reorder threshold."""
    return current_stock < reorder_threshold
