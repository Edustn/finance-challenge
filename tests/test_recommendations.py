import unittest

from finance_challenge.recommendations import (
    Action,
    RecommendationInput,
    ResearchSignal,
    recommend_position,
)


class RecommendationTests(unittest.TestCase):
    def test_unknown_signal_defaults_to_hold(self):
        result = recommend_position(RecommendationInput(
            "LREN3", "moderate", ResearchSignal.UNKNOWN, None, True,
        ))

        self.assertEqual(result.action, Action.HOLD)
        self.assertTrue(result.requires_advisor_review)

    def test_data_quality_issue_blocks_trade(self):
        result = recommend_position(RecommendationInput(
            "CDB", "moderate", ResearchSignal.BUY, "Research note", True,
            data_quality_blocked=True,
        ))

        self.assertEqual(result.action, Action.REVIEW)

    def test_buy_requires_suitability_confirmation(self):
        result = recommend_position(RecommendationInput(
            "LREN3", "moderate", ResearchSignal.BUY, "Research note", False,
        ))

        self.assertEqual(result.action, Action.REVIEW)

    def test_buy_is_allowed_only_with_evidence_and_capacity(self):
        result = recommend_position(RecommendationInput(
            "LREN3", "moderate", ResearchSignal.BUY, "Research note", True,
            concentration_percent=4.0,
        ))

        self.assertEqual(result.action, Action.BUY)
        self.assertTrue(result.requires_advisor_review)

    def test_buy_at_concentration_limit_requires_review(self):
        result = recommend_position(RecommendationInput(
            "LREN3", "moderate", ResearchSignal.BUY, "Research note", True,
            concentration_percent=10.0,
        ))

        self.assertEqual(result.action, Action.REVIEW)


if __name__ == "__main__":
    unittest.main()
