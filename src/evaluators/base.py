from abc import ABC, abstractmethod

from src.evaluators.models import EvaluationResult
from src.runner.models import TranslationResult


class EvaluationProvider(ABC):
    """Contract for an AI-based translation evaluator."""

    @abstractmethod
    def evaluate(
        self,
        result: TranslationResult,
    ) -> EvaluationResult:
        """Evaluate a translation result."""
        raise NotImplementedError