import os

import pytest

from src.evaluators.llm.openai import OpenAIEvaluationProvider
from src.evaluators.models import EvaluationResult
from src.runner.models import TranslationResult


pytestmark = pytest.mark.integration


def create_translation_result():
    return TranslationResult(
        test_case_id="LIVE_HI_EN_001",
        provider="manual",
        model="unknown",
        source_language="hi",
        target_language="en",
        source_text="मुझे कल सुबह दस बजे दिल्ली जाना है।",
        reference_translation="I need to go to Delhi tomorrow at 10 AM.",
        translated_text="I need to go to Delhi tomorrow at 10 AM.",
    )


@pytest.mark.skipif(
    not os.getenv("OPENAI_API_KEY"),
    reason="OPENAI_API_KEY is not configured",
)
def test_openai_live_evaluation():
    evaluator = OpenAIEvaluationProvider(
        model="gpt-5-mini",
    )

    result = evaluator.evaluate(
        create_translation_result()
    )

    assert isinstance(result, EvaluationResult)

    assert 1 <= result.semantic_accuracy.score <= 5
    assert 1 <= result.completeness.score <= 5
    assert 1 <= result.intent_preservation.score <= 5
    assert 1 <= result.context.score <= 5
    assert 1 <= result.fluency.score <= 5