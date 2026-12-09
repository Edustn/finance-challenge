"""Run the supplied Albert case locally from input ingestion to letter prompt."""

import json
from decimal import Decimal
from pathlib import Path

from finance_challenge.extraction import Evidence
from finance_challenge.ai import OpenAIResponsesTextGenerator, generate_with_optional_model
from finance_challenge.letter import LetterEvidencePack, build_letter_prompt, validate_letter_text
from finance_challenge.macro import MacroOutlook, derive_asset_class_implications
from finance_challenge.price_data import (
    EquityPosition,
    assess_equity_price_coverage,
    calculate_constant_quantity_impacts,
    load_price_snapshots,
)
from finance_challenge.recommendations import RecommendationInput, ResearchSignal, recommend_position


ROOT = Path(__file__).parents[1]


def build_case_result(*, use_model: bool = True):
    positions = (
        EquityPosition("LREN3", Decimal("1642"), Decimal("27812.04")),
        EquityPosition("MRFG3", Decimal("1504"), Decimal("15432.89")),
        EquityPosition("ARZZ3", Decimal("193"), Decimal("10923.72")),
        EquityPosition("HAPV3", Decimal("1547"), Decimal("6143.14")),
    )
    prices = load_price_snapshots(ROOT / "inputs/original/profitability_calc_wip.csv")
    coverage = assess_equity_price_coverage(positions, prices)
    impacts = calculate_constant_quantity_impacts(positions, prices)
    recommendations = tuple(
        recommend_position(RecommendationInput(
            asset=position.asset,
            risk_profile="moderate",
            research_signal=ResearchSignal.UNKNOWN,
            research_source=None,
            suitability_confirmed=True,
        ))
        for position in positions
    )
    outlook = MacroOutlook(
        reference_date="2025-05-07",
        source="XP Macro Research, supplied challenge input",
        projected_ipca_2025_percent=6.1,
        projected_selic_2025_percent=15.5,
        projected_gdp_growth_2025_percent=2.0,
        projected_usd_brl_2025=6.2,
        key_risks=("persistent inflation", "fiscal sustainability", "exchange-rate volatility"),
    )
    macro_implications = derive_asset_class_implications(outlook)
    evidence = tuple(Evidence(
        field="price_impact",
        value=f"{impact.asset}: {impact.absolute_change:.2f}",
        source="profitability_calc_wip.csv + portfolio snapshot",
        confidence="medium",
        excerpt="constant-quantity price-impact proxy",
    ) for impact in impacts)
    prompt = build_letter_prompt(LetterEvidencePack(
        client_name="Albert da Silva",
        reference_date="2025-05-07",
        performance_summary=f"Stock-only price-impact proxy: {sum((item.absolute_change for item in impacts), Decimal('0')):.2f} BRL.",
        macro_summary="; ".join(item.implication for item in macro_implications),
        recommendation_summary="All positions require hold/review because no attributable research signal was supplied.",
        limitations=("This is not a total portfolio return.", "Fund and fixed-income monthly valuations are unavailable."),
        evidence=evidence,
    ))
    generator = OpenAIResponsesTextGenerator.from_environment() if use_model else None
    model_error = None
    model_validation = None
    try:
        model_output = generate_with_optional_model(prompt, generator)
    except Exception as exc:  # pragma: no cover - exercised only in live environments
        model_output = None
        model_error = type(exc).__name__
    if model_output:
        validation_errors = validate_letter_text(model_output, "Albert da Silva")
        model_validation = "passed" if not validation_errors else f"failed: {'; '.join(validation_errors)}"
        work_dir = ROOT / "work"
        work_dir.mkdir(exist_ok=True)
        (work_dir / "live_model_response.txt").write_text(model_output, encoding="utf-8")
    return {
        "status": "ok",
        "coverage_missing_assets": list(coverage.missing_assets),
        "equity_positions_processed": len(impacts),
        "constant_quantity_proxy_brl": str(sum((item.absolute_change for item in impacts), Decimal("0"))),
        "recommendation_actions": [item.action.value for item in recommendations],
        "prompt_ready": bool(prompt),
        "model_call": (
            "completed" if model_output
            else f"failed: {model_error}" if model_error
            else "skipped: OPENAI_API_KEY is not configured"
        ),
        "model_response_chars": len(model_output) if model_output else 0,
        "model_validation": model_validation,
        "model_error": model_error,
    }
def main():
    print(json.dumps(build_case_result(), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
