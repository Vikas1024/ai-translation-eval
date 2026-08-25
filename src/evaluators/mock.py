from src.evaluators.base import EvaluationProvider
from src.evaluators.models import EvaluationResult, EvaluationDimension
from src.runner.models import TranslationResult


class MockEvaluationProvider(EvaluationProvider):
    """Deterministic evaluator used for framework testing."""

    def evaluate(
        self,
        result: TranslationResult,
    ) -> EvaluationResult:

        return EvaluationResult(
            semantic_accuracy=EvaluationDimension(
                score=5,
                reason="Mock evaluation.",
            ),
            completeness=EvaluationDimension(
                score=5,
                reason="Mock evaluation.",
            ),
            intent_preservation=EvaluationDimension(
                score=5,
                reason="Mock evaluation.",
            ),
            context=EvaluationDimension(
                score=5,
                reason="Mock evaluation.",
            ),
            fluency=EvaluationDimension(
                score=5,
                reason="Mock evaluation.",
            ),
        )