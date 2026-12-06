"""Transparent calculations for the profitability section of the case.

These functions deliberately operate on prices only. A price return is not a portfolio
return when quantities, cash flows, dividends, fees, or valuation dates are unknown.
"""

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class PriceSnapshot:
    """Two prices for the same asset and comparable valuation dates."""

    asset: str
    current_price: Decimal
    previous_price: Decimal


def calculate_price_return(snapshot: PriceSnapshot) -> Decimal:
    """Return the simple price variation as a decimal fraction.

    Raises:
        ValueError: if either price is not positive or the asset name is empty.
    """

    if not snapshot.asset.strip():
        raise ValueError("asset must not be empty")
    if snapshot.current_price <= 0 or snapshot.previous_price <= 0:
        raise ValueError("prices must be positive")
    return (snapshot.current_price / snapshot.previous_price) - Decimal("1")
