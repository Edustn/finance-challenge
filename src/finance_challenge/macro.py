"""Structured macro facts from the supplied XP research document."""

from dataclasses import dataclass
from enum import StrEnum


class AssetClass(StrEnum):
    STOCKS = "stocks"
    FIXED_INCOME = "fixed_income"
    MULTI_MARKET = "multi_market"
    CASH = "cash"


@dataclass(frozen=True)
class MacroOutlook:
    reference_date: str
    source: str
    projected_ipca_2025_percent: float
    projected_selic_2025_percent: float
    projected_gdp_growth_2025_percent: float
    projected_usd_brl_2025: float
    key_risks: tuple[str, ...]


@dataclass(frozen=True)
class AssetClassImplication:
    asset_class: AssetClass
    implication: str
    confidence: str


def derive_asset_class_implications(outlook: MacroOutlook) -> tuple[AssetClassImplication, ...]:
    """Translate supplied macro facts into cautious, non-personalized context."""

    return (
        AssetClassImplication(
            AssetClass.FIXED_INCOME,
            f"High projected Selic ({outlook.projected_selic_2025_percent:.2f}% p.a.) supports reviewing the role of post-fixed fixed income, subject to issuer and liquidity analysis.",
            "medium",
        ),
        AssetClassImplication(
            AssetClass.STOCKS,
            "Slower projected growth and persistent inflation support discussing volatility and diversification rather than inferring a directional trade.",
            "medium",
        ),
        AssetClassImplication(
            AssetClass.MULTI_MARKET,
            "A fragile external and fiscal backdrop supports checking mandate, liquidity, and drawdown behavior before making allocation changes.",
            "low",
        ),
    )
