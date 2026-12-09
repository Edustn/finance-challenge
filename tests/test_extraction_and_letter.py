import unittest
from decimal import Decimal

from finance_challenge.extraction import (
    Evidence,
    ExtractedHolding,
    FinancialExtraction,
    build_extraction_prompt,
    validate_extraction,
)
from finance_challenge.letter import LetterEvidencePack, build_letter_prompt, validate_letter_text


class ExtractionAndLetterTests(unittest.TestCase):
    def test_extraction_validation_requires_provenance(self):
        extraction = FinancialExtraction(
            client_name="Albert",
            reference_date="2025-05-07",
            risk_profile="moderate",
            holdings=(ExtractedHolding("LREN3", "stocks", Decimal("10"), Decimal("5"), ()),),
            missing_fields=(),
            ambiguities=(),
            evidence=(Evidence("risk_profile", "moderate", "risk.txt", "high", "Moderado"),),
        )

        self.assertEqual(validate_extraction(extraction), ())

    def test_extraction_validation_rejects_invalid_confidence(self):
        evidence = Evidence("risk_profile", "moderate", "risk.txt", "certain", "Moderado")
        extraction = FinancialExtraction(None, None, None, (), (), (), (evidence,))

        self.assertIn("invalid confidence", validate_extraction(extraction)[0])

    def test_prompts_keep_extraction_and_generation_in_english(self):
        prompt = build_extraction_prompt("portfolio.txt", "Albert da Silva")

        self.assertIn("Return JSON", prompt)
        self.assertIn("portfolio.txt", prompt)

    def test_letter_prompt_requires_portuguese_and_limits_claims(self):
        pack = LetterEvidencePack(
            client_name="Albert",
            reference_date="2025-05-07",
            performance_summary="Stocks have a price-only proxy.",
            macro_summary="Inflation remains pressured.",
            recommendation_summary="Advisor review is required.",
            limitations=("Fund valuations are stale.",),
            evidence=(Evidence("risk_profile", "moderate", "risk.txt", "high", "Moderado"),),
        )

        prompt = build_letter_prompt(pack)

        self.assertIn("Brazilian Portuguese", prompt)
        self.assertIn("Do not add numbers", prompt)
        self.assertIn("Fund valuations are stale.", prompt)
        self.assertIn("Address the letter to the client named above exactly", prompt)

    def test_letter_validation_requires_expected_client(self):
        self.assertEqual(validate_letter_text("Prezado Albert, segue o relatório.", "Albert"), ())
        self.assertIn("expected client name", validate_letter_text("Prezado João, segue o relatório.", "Albert")[0])

    def test_letter_validation_rejects_autonomous_order_language(self):
        errors = validate_letter_text("Prezado Albert, execute uma ordem autônoma.", "Albert")
        self.assertIn("autonomous order", errors[0])


if __name__ == "__main__":
    unittest.main()
