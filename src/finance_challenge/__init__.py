"""Deterministic building blocks for the finance challenge."""

from .profitability import PriceSnapshot, calculate_price_return

__all__ = ["PriceSnapshot", "calculate_price_return"]
