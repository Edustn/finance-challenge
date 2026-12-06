"""Optional text-generation boundary; the core workflow does not require an API key."""

from dataclasses import dataclass
import json
import os
from urllib.request import Request, urlopen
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


@dataclass(frozen=True)
class OpenAIResponsesTextGenerator:
    """Minimal Responses API adapter using credentials from the process environment."""

    api_key: str
    model: str = "gpt-4o-mini"
    endpoint: str = "https://api.openai.com/v1/responses"
    timeout_seconds: int = 60

    @classmethod
    def from_environment(cls) -> "OpenAIResponsesTextGenerator | None":
        api_key = os.environ.get("OPENAI_API_KEY", "").strip()
        if not api_key:
            return None
        return cls(api_key=api_key, model=os.environ.get("OPENAI_MODEL", "gpt-4o-mini"))

    def generate(self, prompt: str) -> str:
        if not prompt.strip():
            raise ValueError("prompt must not be empty")
        request = Request(
            self.endpoint,
            data=json.dumps({"model": self.model, "input": prompt}).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        with urlopen(request, timeout=self.timeout_seconds) as response:
            payload = json.load(response)
        output_text = payload.get("output_text")
        if output_text:
            return output_text
        for item in payload.get("output", []):
            for content in item.get("content", []):
                if content.get("type") in {"output_text", "text"} and content.get("text"):
                    return content["text"]
        raise ValueError("OpenAI response did not contain output text")
