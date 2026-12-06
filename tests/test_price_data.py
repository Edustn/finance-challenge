import unittest
from decimal import Decimal
from pathlib import Path

from finance_challenge.price_data import (
    EquityPosition,
    assess_equity_price_coverage,
    calculate_constant_quantity_impacts,
    load_price_snapshots,
)


class PriceDataTests(unittest.TestCase):
    def test_loads_supplied_csv_with_utf8_bom(self):
        path = Path(__file__).parents[1] / "inputs/original/profitability_calc_wip.csv"

        snapshots = load_price_snapshots(path)

        self.assertEqual(snapshots["LREN3"].current_price, Decimal("16.94"))
        self.assertEqual(len(snapshots), 12)

    def test_reports_complete_coverage_for_equity_positions(self):
        path = Path(__file__).parents[1] / "inputs/original/profitability_calc_wip.csv"
        positions = (
            EquityPosition("LREN3", Decimal("1642"), Decimal("27812.04")),
            EquityPosition("MRFG3", Decimal("1504"), Decimal("15432.89")),
            EquityPosition("ARZZ3", Decimal("193"), Decimal("10923.72")),
            EquityPosition("HAPV3", Decimal("1547"), Decimal("6143.14")),
        )

        coverage = assess_equity_price_coverage(positions, load_price_snapshots(path))

        self.assertEqual(len(coverage.available), 4)
        self.assertEqual(coverage.missing_assets, ())

    def test_reports_missing_price_data(self):
        positions = (EquityPosition("UNKNOWN", Decimal("1"), Decimal("10")),)

        coverage = assess_equity_price_coverage(positions, {})

        self.assertEqual(coverage.available, ())
        self.assertEqual(coverage.missing_assets, ("UNKNOWN",))

    def test_calculates_constant_quantity_price_impact(self):
        path = Path(__file__).parents[1] / "inputs/original/profitability_calc_wip.csv"
        position = (EquityPosition("LREN3", Decimal("1642"), Decimal("27812.04")),)

        impact = calculate_constant_quantity_impacts(position, load_price_snapshots(path))[0]

        self.assertEqual(impact.previous_value, Decimal("25533.10"))
        self.assertEqual(impact.current_value, Decimal("27815.48"))
        self.assertEqual(impact.absolute_change, Decimal("2282.38"))


if __name__ == "__main__":
    unittest.main()
