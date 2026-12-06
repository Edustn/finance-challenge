import unittest
from datetime import date
from decimal import Decimal

from finance_challenge.portfolio import Holding, PortfolioSnapshot, validate_snapshot


class ValidateSnapshotTests(unittest.TestCase):
    def test_flags_stale_fund_valuation(self):
        snapshot = PortfolioSnapshot(
            date(2025, 5, 7),
            Decimal("100"),
            Decimal("0"),
            (Holding("Example fund", "fund", Decimal("100"), Decimal("100"), date(2024, 4, 4)),),
        )

        issues = validate_snapshot(snapshot)

        self.assertEqual(issues[0].code, "STALE_VALUATION")
        self.assertEqual(issues[0].severity, "warning")

    def test_flags_matured_fixed_income_position(self):
        snapshot = PortfolioSnapshot(
            date(2025, 5, 7),
            Decimal("100"),
            Decimal("0"),
            (Holding("Example CDB", "fixed_income", Decimal("100"), Decimal("100"), maturity_date=date(2024, 9, 5)),),
        )

        issues = validate_snapshot(snapshot)

        self.assertEqual(issues[0].code, "MATURED_POSITION")
        self.assertEqual(issues[0].severity, "error")

    def test_accepts_balanced_allocations(self):
        snapshot = PortfolioSnapshot(
            date(2025, 5, 7),
            Decimal("100"),
            Decimal("0"),
            (
                Holding("Stocks", "stocks", Decimal("50"), Decimal("50")),
                Holding("Funds", "funds", Decimal("50"), Decimal("50")),
            ),
        )

        self.assertEqual(validate_snapshot(snapshot), ())


if __name__ == "__main__":
    unittest.main()
