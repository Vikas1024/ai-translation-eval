import pytest

from src.providers.base import TranslationProvider
from src.providers.mock import MockTranslationProvider
from src.providers.openai import OpenAITranslationProvider


class FakeMessage:
    content = "I need to go to Delhi tomorrow at 10 AM."


class FakeChoice:
    message = FakeMessage()


class FakeResponse:
    choices = [FakeChoice()]


class FakeCompletions:
    def __init__(self):
        self.kwargs = None

    def create(self, **kwargs):
        self.kwargs = kwargs
        return FakeResponse()


class FakeChat:
    def __init__(self):
        self.completions = FakeCompletions()


class FakeClient:
    def __init__(self):
        self.chat = FakeChat()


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


def test_openai_provider_returns_translation_and_builds_request():
    client = FakeClient()
    provider = OpenAITranslationProvider(model="test-model", client=client)

    result = provider.translate(
        text="मुझे दिल्ली जाना है।",
        source_language="hi",
        target_language="en",
    )

    assert result == "I need to go to Delhi tomorrow at 10 AM."
    assert client.chat.completions.kwargs["model"] == "test-model"
    assert client.chat.completions.kwargs["temperature"] == 0
    prompt = client.chat.completions.kwargs["messages"][1]["content"]
    assert "Source language: hi" in prompt
    assert "Target language: en" in prompt
    assert "मुझे दिल्ली जाना है।" in prompt


def test_openai_provider_rejects_blank_source_text():
    provider = OpenAITranslationProvider(
        model="test-model",
        client=FakeClient(),
    )

    with pytest.raises(ValueError, match="Source text"):
        provider.translate("   ", "hi", "en")


def test_openai_provider_rejects_empty_response():
    class EmptyCompletions:
        def create(self, **kwargs):
            class EmptyMessage:
                content = "   "

            class EmptyChoice:
                message = EmptyMessage()

            class EmptyResponse:
                choices = [EmptyChoice()]

            return EmptyResponse()

    class EmptyClient:
        class Chat:
            completions = EmptyCompletions()

        chat = Chat()

    provider = OpenAITranslationProvider(
        model="test-model",
        client=EmptyClient(),
    )

    with pytest.raises(ValueError, match="empty translation"):
        provider.translate("नमस्ते", "hi", "en")
