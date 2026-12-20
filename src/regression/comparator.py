from pydantic import BaseModel, Field

from src.evaluators.models import EvaluationResult


class DimensionRegression(BaseModel):
    """Score movement for one evaluation dimension."""

    dimension: str
    baseline_score: int = Field(ge=1, le=5)
    current_score: int = Field(ge=1, le=5)
    drop: int = Field(ge=0, le=4)


class RegressionComparator:
    """Compares two evaluations using an explicit score-drop threshold."""

    DIMENSIONS = (
        "semantic_accuracy",
        "completeness",
        "intent_preservation",
        "context",
        "fluency",
    )

    def compare(
        self,
        baseline: EvaluationResult,
        current: EvaluationResult,
        threshold: int = 1,
    ) -> list[DimensionRegression]:
        if threshold < 1 or threshold > 4:
            raise ValueError("threshold must be between 1 and 4")

        regressions: list[DimensionRegression] = []

        for dimension in self.DIMENSIONS:
            baseline_score = getattr(baseline, dimension).score
            current_score = getattr(current, dimension).score
            drop = baseline_score - current_score

            if drop >= threshold:
                regressions.append(
                    DimensionRegression(
                        dimension=dimension,
                        baseline_score=baseline_score,
                        current_score=current_score,
                        drop=drop,
                    )
                )

        return regressions
