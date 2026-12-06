import unittest

from finance_challenge.ai import MockTextGenerator, generate_with_optional_model
from finance_challenge.rendering import render_letter_html


class AiAndRenderingTests(unittest.TestCase):
    def test_optional_model_can_be_absent(self):
        self.assertIsNone(generate_with_optional_model("prompt", None))

    def test_mock_model_is_available_for_repeatable_tests(self):
        self.assertEqual(
            generate_with_optional_model("prompt", MockTextGenerator("draft")),
            "draft",
        )

    def test_rendering_escapes_user_fields(self):
        html = render_letter_html("Olá <cliente>", "<p>Resumo</p>", "A & B", "07/05/2025")

        self.assertIn("Olá &lt;cliente&gt;", html)
        self.assertIn("A &amp; B", html)
        self.assertIn("Material informativo", html)


if __name__ == "__main__":
    unittest.main()
