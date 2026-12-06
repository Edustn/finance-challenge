"""Optional text-generation boundary; the core workflow does not require an API key."""

from dataclasses import dataclass
from typing import Protocol


class TextGenerator(Protocol):
    def generate(self, prompt: str) -> str:
        """Generate text from a fully validated prompt."""


@dataclass(frozen=True)
class MockTextGenerator:
    """Deterministic test double for the optional language-model step."""

    response: str

    def generate(self, prompt: str) -> str:
        if not prompt.strip():
            raise ValueError("prompt must not be empty")
        return self.response


def generate_with_optional_model(prompt: str, generator: TextGenerator | None) -> str | None:
    """Generate only when an adapter is configured; otherwise return no model output."""

    if generator is None:
        return None
    return generator.generate(prompt)
