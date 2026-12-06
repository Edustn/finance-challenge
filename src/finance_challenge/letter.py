"""Evidence-first letter generation boundaries."""

from dataclasses import dataclass

from .extraction import Evidence


@dataclass(frozen=True)
class LetterEvidencePack:
    client_name: str
    reference_date: str
    performance_summary: str
    macro_summary: str
    recommendation_summary: str
    limitations: tuple[str, ...]
    evidence: tuple[Evidence, ...]


def build_letter_prompt(pack: LetterEvidencePack, advisor_style: str = "clear and consultative") -> str:
    """Build the English generation prompt; the expected letter language is Portuguese."""

    evidence_lines = "\n".join(
        f"- {item.field}: {item.value} (source={item.source}, confidence={item.confidence})"
        for item in pack.evidence
    )
    limitations = "\n".join(f"- {item}" for item in pack.limitations)
    return f"""Write a concise monthly investment letter in Brazilian Portuguese.

Client: {pack.client_name}
Reference date: {pack.reference_date}
Advisor communication style: {advisor_style}

Use only the evidence below. Do not add numbers, assets, dates, forecasts, or trade
recommendations that are not present. Clearly distinguish observed performance from a
price-only proxy and state material data limitations. Recommendations must be framed as
items for advisor review, never as an autonomous order. Keep the letter within two pages.

Performance context:
{pack.performance_summary}

Macro context:
{pack.macro_summary}

Recommendation context:
{pack.recommendation_summary}

Known limitations:
{limitations}

Evidence:
{evidence_lines}
"""
