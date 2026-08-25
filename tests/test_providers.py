import pytest

from src.providers.base import TranslationProvider
from src.providers.mock import MockTranslationProvider


def test_mock_provider_returns_translation():
    provider = MockTranslationProvider()

    result = provider.translate(
        text="नमस्ते",
        source_language="hi",
        target_language="en",
    )

    assert result == "[en] नमस्ते"


def test_mock_provider_implements_translation_provider():
    provider = MockTranslationProvider()

    assert isinstance(provider, TranslationProvider)


def test_translation_provider_cannot_be_instantiated():
    with pytest.raises(TypeError):
        TranslationProvider()