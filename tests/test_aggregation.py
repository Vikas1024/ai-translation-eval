import pytest

from src.evaluators.aggregation import (
    AggregatedEvaluation,
    EvaluationAggregator,
)
from src.evaluators.models import (
    EvaluationDimension,
    EvaluationResult,
)


def create_evaluation(score: int) -> EvaluationResult:
    dimension = EvaluationDimension(
        score=score,
        reason="Test evaluation.",
    )

    return EvaluationResult(
        semantic_accuracy=dimension,
        completeness=dimension,
        intent_preservation=dimension,
        context=dimension,
        fluency=dimension,
    )


def test_single_judge_aggregation():
    aggregator = EvaluationAggregator()

    result = aggregator.aggregate(
        [create_evaluation(5)]
    )

    assert isinstance(result, AggregatedEvaluation)
    assert result.judge_count == 1
    assert result.semantic_accuracy.score == 5
    assert result.semantic_accuracy.min_score == 5
    assert result.semantic_accuracy.max_score == 5
    assert result.semantic_accuracy.variance == 0


def test_multiple_judges_are_averaged():
    aggregator = EvaluationAggregator()

    result = aggregator.aggregate(
        [
            create_evaluation(5),
            create_evaluation(4),
            create_evaluation(3),
        ]
    )

    assert result.judge_count == 3
    assert result.semantic_accuracy.score == 4
    assert result.semantic_accuracy.min_score == 3
    assert result.semantic_accuracy.max_score == 5


def test_judge_disagreement_is_detected():
    aggregator = EvaluationAggregator()

    result = aggregator.aggregate(
        [
            create_evaluation(5),
            create_evaluation(1),
        ]
    )

    assert result.semantic_accuracy.score == 3
    assert result.semantic_accuracy.min_score == 1
    assert result.semantic_accuracy.max_score == 5
    assert result.semantic_accuracy.variance == 4


def test_empty_evaluation_list_is_rejected():
    aggregator = EvaluationAggregator()

    with pytest.raises(ValueError):
        aggregator.aggregate([])