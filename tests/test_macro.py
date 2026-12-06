import unittest

from finance_challenge.macro import AssetClass, MacroOutlook, derive_asset_class_implications


class MacroImplicationTests(unittest.TestCase):
    def test_returns_one_cautious_implication_per_relevant_class(self):
        outlook = MacroOutlook(
            reference_date="2025-05-07",
            source="XP Macro Research, supplied challenge input",
            projected_ipca_2025_percent=6.1,
            projected_selic_2025_percent=15.5,
            projected_gdp_growth_2025_percent=2.0,
            projected_usd_brl_2025=6.2,
            key_risks=("persistent inflation", "fiscal sustainability", "exchange-rate volatility"),
        )

        implications = derive_asset_class_implications(outlook)

        self.assertEqual({item.asset_class for item in implications}, {
            AssetClass.FIXED_INCOME,
            AssetClass.STOCKS,
            AssetClass.MULTI_MARKET,
        })
        self.assertTrue(all(item.confidence in {"low", "medium", "high"} for item in implications))


if __name__ == "__main__":
    unittest.main()
