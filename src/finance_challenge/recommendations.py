"""Explainable recommendation rules with an explicit human-review boundary."""

from dataclasses import dataclass
from enum import StrEnum


class Action(StrEnum):
    BUY = "buy"
    SELL = "sell"
    HOLD = "hold"
    REVIEW = "review"


class ResearchSignal(StrEnum):
    BUY = "buy"
    SELL = "sell"
    HOLD = "hold"
    UNKNOWN = "unknown"


@dataclass(frozen=True)
class RecommendationInput:
    asset: str
    risk_profile: str
    research_signal: ResearchSignal
    research_source: str | None
    suitability_confirmed: bool
    data_quality_blocked: bool = False
    concentration_percent: float | None = None
    max_concentration_percent: float = 10.0


@dataclass(frozen=True)
class Recommendation:
    asset: str
    action: Action
    rationale: str
    requires_advisor_review: bool


def recommend_position(inputs: RecommendationInput) -> Recommendation:
    """Return a recommendation only when the required evidence is present.

    Price movement alone is never treated as a buy or sell signal.
    """

    if not inputs.asset.strip():
        raise ValueError("asset must not be empty")
    if inputs.data_quality_blocked:
        return Recommendation(
            inputs.asset,
            Action.REVIEW,
            "Data-quality issues must be resolved before considering a trade.",
            True,
        )
    if inputs.research_signal is ResearchSignal.UNKNOWN or not inputs.research_source:
        return Recommendation(
            inputs.asset,
            Action.HOLD,
            "No attributable research signal is available; do not infer a trade from price movement.",
            True,
        )
    if inputs.research_signal is ResearchSignal.BUY and not inputs.suitability_confirmed:
        return Recommendation(
            inputs.asset,
            Action.REVIEW,
            "Research supports a buy signal, but suitability is not confirmed for this client.",
            True,
        )
    if (
        inputs.research_signal is ResearchSignal.BUY
        and inputs.concentration_percent is not None
        and inputs.concentration_percent >= inputs.max_concentration_percent
    ):
        return Recommendation(
            inputs.asset,
            Action.REVIEW,
            "Research supports a buy signal, but the position is already at the concentration limit.",
            True,
        )
    return Recommendation(
        inputs.asset,
        Action(inputs.research_signal.value),
        f"Action follows the attributable research signal from {inputs.research_source}.",
        True,
    )
