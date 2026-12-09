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

Client name (must be used exactly): {pack.client_name}
Reference date: {pack.reference_date}
Advisor communication style: {advisor_style}

Use only the evidence below. Do not add numbers, assets, dates, forecasts, or trade
recommendations that are not present. Clearly distinguish observed performance from a
price-only proxy and state material data limitations. Recommendations must be framed as
items for advisor review, never as an autonomous order. Keep the letter within two pages.
Address the letter to the client named above exactly; never substitute another name.
If a value is a proxy or is not validated as total portfolio return, label it as such.
The output is a draft for advisor review, not an autonomous recommendation.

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


def validate_letter_text(text: str, expected_client_name: str) -> tuple[str, ...]:
    """Validate basic identity and safety boundaries before rendering a letter."""

    errors: list[str] = []
    if not text.strip():
        errors.append("letter text must not be empty")
    if expected_client_name.strip() and expected_client_name not in text:
        errors.append("letter must contain the expected client name")
    lowered = text.lower()
    if "ordem autônoma" in lowered or "ordem automatica" in lowered:
        errors.append("letter must not present an autonomous order")
    return tuple(errors)
