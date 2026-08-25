from abc import ABC, abstractmethod


class TranslationProvider(ABC):
    """Contract for any translation provider."""

    @abstractmethod
    def translate(
        self,
        text: str,
        source_language: str,
        target_language: str,
    ) -> str:
        """Translate text from source language to target language."""
        raise NotImplementedError