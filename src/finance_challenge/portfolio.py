"""Normalized portfolio structures and deterministic data-quality checks."""

from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from typing import Iterable


@dataclass(frozen=True)
class Holding:
    asset: str
    asset_class: str
    market_value: Decimal
    allocation: Decimal
    valuation_date: date | None = None
    maturity_date: date | None = None


@dataclass(frozen=True)
class PortfolioSnapshot:
    reference_date: date
    total_invested: Decimal
    available_cash: Decimal
    holdings: tuple[Holding, ...]


@dataclass(frozen=True)
class DataQualityIssue:
    code: str
    severity: str
    message: str
    asset: str | None = None


def validate_snapshot(snapshot: PortfolioSnapshot) -> tuple[DataQualityIssue, ...]:
    """Return issues that must be surfaced before interpretation or recommendations."""

    issues: list[DataQualityIssue] = []
    allocation_total = sum((holding.allocation for holding in snapshot.holdings), Decimal("0"))
    if abs(allocation_total - Decimal("100")) > Decimal("0.05"):
        issues.append(DataQualityIssue(
            "ALLOCATION_TOTAL_MISMATCH",
            "error",
            f"Holding allocations sum to {allocation_total:.2f}%, not 100%.",
        ))

    for holding in snapshot.holdings:
        if holding.valuation_date and holding.valuation_date < snapshot.reference_date:
            issues.append(DataQualityIssue(
                "STALE_VALUATION",
                "warning",
                "The valuation date is earlier than the portfolio reference date.",
                holding.asset,
            ))
        if holding.maturity_date and holding.maturity_date < snapshot.reference_date:
            issues.append(DataQualityIssue(
                "MATURED_POSITION",
                "error",
                "The position maturity date is earlier than the portfolio reference date.",
                holding.asset,
            ))
    return tuple(issues)


def holdings_by_asset_class(snapshot: PortfolioSnapshot) -> dict[str, Decimal]:
    """Aggregate market values by asset class without applying assumptions."""

    totals: dict[str, Decimal] = {}
    for holding in snapshot.holdings:
        totals[holding.asset_class] = totals.get(holding.asset_class, Decimal("0")) + holding.market_value
    return totals
