"""Deterministic building blocks for the finance challenge."""

from .portfolio import DataQualityIssue, Holding, PortfolioSnapshot, validate_snapshot
from .price_data import EquityPosition, EquityPriceImpact, calculate_constant_quantity_impacts
from .profitability import PriceSnapshot, calculate_price_return
from .recommendations import Action, Recommendation, RecommendationInput, ResearchSignal, recommend_position
from .macro import AssetClass, AssetClassImplication, MacroOutlook, derive_asset_class_implications
from .extraction import Evidence, ExtractedHolding, FinancialExtraction, build_extraction_prompt, validate_extraction
from .letter import LetterEvidencePack, build_letter_prompt

__all__ = [
    "DataQualityIssue",
    "Action",
    "AssetClass",
    "AssetClassImplication",
    "Evidence",
    "ExtractedHolding",
    "FinancialExtraction",
    "LetterEvidencePack",
    "EquityPosition",
    "EquityPriceImpact",
    "Holding",
    "PortfolioSnapshot",
    "PriceSnapshot",
    "Recommendation",
    "RecommendationInput",
    "ResearchSignal",
    "MacroOutlook",
    "calculate_constant_quantity_impacts",
    "recommend_position",
    "derive_asset_class_implications",
    "build_extraction_prompt",
    "build_letter_prompt",
    "validate_extraction",
    "calculate_price_return",
    "validate_snapshot",
]
