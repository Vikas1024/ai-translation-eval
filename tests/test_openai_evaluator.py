from src.evaluators.llm.openai import OpenAIEvaluationProvider
from src.evaluators.models import EvaluationResult
from src.runner.models import TranslationResult


class FakeMessage:
    content = """
    {
        "semantic_accuracy": {
            "score": 5,
            "reason": "Meaning is fully preserved."
        },
        "completeness": {
            "score": 5,
            "reason": "No information is missing."
        },
        "intent_preservation": {
            "score": 5,
            "reason": "The intent is preserved."
        },
        "context": {
            "score": 5,
            "reason": "The context is preserved."
        },
        "fluency": {
            "score": 5,
            "reason": "The translation is natural."
        }
    }
    """


class FakeChoice:
    message = FakeMessage()


class FakeResponse:
    choices = [FakeChoice()]


class FakeCompletions:
    def create(self, **kwargs):
        return FakeResponse()


class FakeChat:
    completions = FakeCompletions()


class FakeClient:
    chat = FakeChat()


def create_translation_result():
    return TranslationResult(
        test_case_id="HI_EN_001",
        provider="mock",
        model="mock-v1",
        source_language="hi",
        target_language="en",
        source_text="नमस्ते",
        reference_translation="Hello",
        translated_text="Hello",
    )


def test_openai_evaluator_returns_evaluation_result():
    evaluator = OpenAIEvaluationProvider(
        model="test-model",
        client=FakeClient(),
    )

    result = evaluator.evaluate(
        create_translation_result()
    )

    assert isinstance(result, EvaluationResult)
    assert result.semantic_accuracy.score == 5
    assert result.completeness.score == 5
    assert result.fluency.score == 5