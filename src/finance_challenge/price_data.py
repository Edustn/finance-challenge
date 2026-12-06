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
