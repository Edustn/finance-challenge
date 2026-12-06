"""Provider-agnostic extraction contract for semi-structured financial inputs."""

from dataclasses import dataclass
from decimal import Decimal
from typing import Protocol


@dataclass(frozen=True)
class Evidence:
    field: str
    value: str
    source: str
    confidence: str
    excerpt: str


@dataclass(frozen=True)
class ExtractedHolding:
    asset: str
    asset_class: str
    market_value: Decimal | None
    allocation_percent: Decimal | None
    evidence: tuple[Evidence, ...]


@dataclass(frozen=True)
class FinancialExtraction:
    client_name: str | None
    reference_date: str | None
    risk_profile: str | None
    holdings: tuple[ExtractedHolding, ...]
    missing_fields: tuple[str, ...]
    ambiguities: tuple[str, ...]
    evidence: tuple[Evidence, ...]


class Extractor(Protocol):
    def extract(self, source_text: str, source_name: str) -> FinancialExtraction:
        """Extract the common financial schema from one source."""


def build_extraction_prompt(source_name: str, source_text: str) -> str:
    """Build an English prompt for an LLM structured-output adapter."""

    return f"""You extract financial facts from semi-structured source material.

Return JSON matching the FinancialExtraction schema. Do not calculate returns, infer
missing values, or create recommendations. Every extracted value must include its source
name, confidence (high, medium, or low), and a short verbatim excerpt. Put uncertain
associations in ambiguities and absent required fields in missing_fields.

Source name: {source_name}

Source text:
{source_text}
"""


def validate_extraction(extraction: FinancialExtraction) -> tuple[str, ...]:
    """Validate the extraction contract before financial calculations consume it."""

    errors: list[str] = []
    allowed_confidence = {"high", "medium", "low"}
    for evidence in extraction.evidence:
        if evidence.confidence not in allowed_confidence:
            errors.append(f"invalid confidence for {evidence.field}")
        if not evidence.source or not evidence.excerpt:
            errors.append(f"missing provenance for {evidence.field}")
    for holding in extraction.holdings:
        if not holding.asset:
            errors.append("holding asset must not be empty")
        if holding.allocation_percent is not None and not 0 <= holding.allocation_percent <= 100:
            errors.append(f"invalid allocation for {holding.asset}")
        for evidence in holding.evidence:
            if evidence.confidence not in allowed_confidence:
                errors.append(f"invalid confidence for {evidence.field}")
    return tuple(errors)
