from src.providers.base import TranslationProvider


class MockTranslationProvider(TranslationProvider):
    """Deterministic provider used for testing the framework."""

    def translate(
        self,
        text: str,
        source_language: str,
        target_language: str,
    ) -> str:
        return f"[{target_language}] {text}"