"""CSV price ingestion and coverage reporting for the supplied challenge data."""

import csv
from dataclasses import dataclass
from decimal import Decimal
from pathlib import Path

from .profitability import PriceSnapshot, calculate_price_return


@dataclass(frozen=True)
class EquityPosition:
    asset: str
    quantity: Decimal
    market_value: Decimal


@dataclass(frozen=True)
class PriceCoverage:
    available: tuple[PriceSnapshot, ...]
    missing_assets: tuple[str, ...]


@dataclass(frozen=True)
class EquityPriceImpact:
    asset: str
    previous_value: Decimal
    current_value: Decimal
    absolute_change: Decimal
    price_return: Decimal


def load_price_snapshots(path: str | Path) -> dict[str, PriceSnapshot]:
    """Load positive current and previous prices keyed by ticker symbol."""

    snapshots: dict[str, PriceSnapshot] = {}
    with Path(path).open(newline="", encoding="utf-8-sig") as file:
        for row in csv.DictReader(file):
            asset = row["Asset"].strip()
            snapshots[asset] = PriceSnapshot(
                asset=asset,
                current_price=Decimal(row["Current price"]),
                previous_price=Decimal(row["Last month price"]),
            )
    return snapshots


def assess_equity_price_coverage(
    positions: tuple[EquityPosition, ...],
    snapshots: dict[str, PriceSnapshot],
) -> PriceCoverage:
    """Match stock positions to price data without implying portfolio return."""

    available: list[PriceSnapshot] = []
    missing: list[str] = []
    for position in positions:
        snapshot = snapshots.get(position.asset)
        if snapshot is None:
            missing.append(position.asset)
        else:
            calculate_price_return(snapshot)
            available.append(snapshot)
    return PriceCoverage(tuple(available), tuple(missing))


def calculate_constant_quantity_impacts(
    positions: tuple[EquityPosition, ...],
    snapshots: dict[str, PriceSnapshot],
) -> tuple[EquityPriceImpact, ...]:
    """Estimate stock price impacts using today's quantity for both observations.

    This is a diagnostic proxy, not a time-weighted or money-weighted portfolio return.
    It excludes dividends, fees, taxes, trades, transfers, and any asset without prices.
    """

    impacts: list[EquityPriceImpact] = []
    for position in positions:
        snapshot = snapshots.get(position.asset)
        if snapshot is None:
            continue
        previous_value = position.quantity * snapshot.previous_price
        current_value = position.quantity * snapshot.current_price
        impacts.append(EquityPriceImpact(
            asset=position.asset,
            previous_value=previous_value,
            current_value=current_value,
            absolute_change=current_value - previous_value,
            price_return=calculate_price_return(snapshot),
        ))
    return tuple(impacts)
