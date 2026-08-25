from pydantic import BaseModel, Field

from src.evaluators.models import EvaluationResult


class DimensionAggregate(BaseModel):
    """Aggregated score for one evaluation dimension."""

    score: float = Field(ge=1, le=5)
    min_score: int = Field(ge=1, le=5)
    max_score: int = Field(ge=1, le=5)
    variance: float = Field(ge=0)


class AggregatedEvaluation(BaseModel):
    """Aggregated result across multiple LLM judges."""

    judge_count: int = Field(ge=1)

    semantic_accuracy: DimensionAggregate
    completeness: DimensionAggregate
    intent_preservation: DimensionAggregate
    context: DimensionAggregate
    fluency: DimensionAggregate

class EvaluationAggregator:
    """Aggregates independent evaluation results."""

    DIMENSIONS = (
        "semantic_accuracy",
        "completeness",
        "intent_preservation",
        "context",
        "fluency",
    )

    def aggregate(
        self,
        evaluations: list[EvaluationResult],
    ) -> AggregatedEvaluation:

        if not evaluations:
            raise ValueError(
                "At least one evaluation is required."
            )

        aggregates = {}

        for dimension in self.DIMENSIONS:
            scores = [
                getattr(evaluation, dimension).score
                for evaluation in evaluations
            ]

            mean = sum(scores) / len(scores)

            variance = sum(
                (score - mean) ** 2
                for score in scores
            ) / len(scores)

            aggregates[dimension] = DimensionAggregate(
                score=round(mean, 3),
                min_score=min(scores),
                max_score=max(scores),
                variance=round(variance, 3),
            )

        return AggregatedEvaluation(
            judge_count=len(evaluations),
            **aggregates,
        )