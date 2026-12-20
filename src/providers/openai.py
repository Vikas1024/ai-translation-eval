from openai import OpenAI

from src.providers.base import TranslationProvider


class OpenAITranslationProvider(TranslationProvider):
    """OpenAI-backed translation provider."""

    def __init__(
        self,
        model: str = "gpt-5-mini",
        client: OpenAI | None = None,
    ):
        self.model = model
        self.client = client or OpenAI()

    def translate(
        self,
        text: str,
        source_language: str,
        target_language: str,
    ) -> str:
        if not text.strip():
            raise ValueError("Source text must not be blank.")

        response = self.client.chat.completions.create(
            model=self.model,
            temperature=0,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a professional translation engine. "
                        "Translate faithfully from the requested source "
                        "language to the requested target language. Preserve "
                        "meaning, names, numbers, units, placeholders, URLs, "
                        "and formatting. Return only the translated text."
                    ),
                },
                {
                    "role": "user",
                    "content": (
                        f"Source language: {source_language}\n"
                        f"Target language: {target_language}\n\n"
                        f"Text to translate:\n{text}"
                    ),
                },
            ],
        )

        content = response.choices[0].message.content
        if not isinstance(content, str) or not content.strip():
            raise ValueError("OpenAI returned an empty translation.")

        return content.strip()
