from pydantic import BaseModel, Field


class EvaluationDimension(BaseModel):
    """Evaluation result for a single quality dimension."""

    score: int = Field(ge=1, le=5)
    reason: str = Field(min_length=1)


class EvaluationResult(BaseModel):
    """Structured result produced by an evaluation provider."""

    semantic_accuracy: EvaluationDimension
    completeness: EvaluationDimension
    intent_preservation: EvaluationDimension
    context: EvaluationDimension
    fluency: EvaluationDimension