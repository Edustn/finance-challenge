import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from run_case import build_case_result  # noqa: E402


class LocalApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = build_case_result(use_model=False)

    def test_local_api_pipeline_is_deterministic_by_default(self):
        self.assertEqual(self.result["status"], "ok")
        self.assertEqual(self.result["equity_positions_processed"], 4)
        self.assertEqual(self.result["model_call"], "skipped: OPENAI_API_KEY is not configured")
