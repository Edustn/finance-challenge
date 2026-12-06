import unittest
from decimal import Decimal

from finance_challenge.profitability import PriceSnapshot, calculate_price_return


class CalculatePriceReturnTests(unittest.TestCase):
    def test_returns_simple_price_variation(self):
        snapshot = PriceSnapshot("LREN3", Decimal("16.94"), Decimal("15.55"))

        result = calculate_price_return(snapshot)

        self.assertEqual(result.quantize(Decimal("0.0001")), Decimal("0.0894"))

    def test_rejects_zero_previous_price(self):
        snapshot = PriceSnapshot("LREN3", Decimal("16.94"), Decimal("0"))

        with self.assertRaisesRegex(ValueError, "positive"):
            calculate_price_return(snapshot)

    def test_rejects_missing_asset(self):
        snapshot = PriceSnapshot(" ", Decimal("16.94"), Decimal("15.55"))

        with self.assertRaisesRegex(ValueError, "asset"):
            calculate_price_return(snapshot)


if __name__ == "__main__":
    unittest.main()
