import pytest

from pydantic import ValidationError

from src.evaluators.base import EvaluationProvider
from src.evaluators.models import (
    EvaluationDimension,
    EvaluationResult,
)
from src.evaluators.mock import MockEvaluationProvider
from src.runner.models import TranslationResult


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


def test_mock_evaluator_implements_evaluation_provider():
    evaluator = MockEvaluationProvider()

    assert isinstance(evaluator, EvaluationProvider)


def test_mock_evaluator_returns_evaluation_result():
    evaluator = MockEvaluationProvider()

    result = evaluator.evaluate(
        create_translation_result()
    )

    assert isinstance(result, EvaluationResult)


def test_evaluation_contains_all_dimensions():
    evaluator = MockEvaluationProvider()

    result = evaluator.evaluate(
        create_translation_result()
    )

    assert result.semantic_accuracy.score == 5
    assert result.completeness.score == 5
    assert result.intent_preservation.score == 5
    assert result.context.score == 5
    assert result.fluency.score == 5


def test_evaluation_scores_are_between_one_and_five():
    evaluator = MockEvaluationProvider()

    result = evaluator.evaluate(
        create_translation_result()
    )

    dimensions = [
        result.semantic_accuracy,
        result.completeness,
        result.intent_preservation,
        result.context,
        result.fluency,
    ]

    for dimension in dimensions:
        assert 1 <= dimension.score <= 5


def test_invalid_evaluation_score_is_rejected():
    with pytest.raises(ValidationError):
        EvaluationDimension(
            score=6,
            reason="Invalid score.",
        )


def test_empty_evaluation_reason_is_rejected():
    with pytest.raises(ValidationError):
        EvaluationDimension(
            score=5,
            reason="",
        )