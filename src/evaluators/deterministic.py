import re
from typing import Any

from pydantic import BaseModel


class DeterministicCheckResult(BaseModel):
    """Result of a single deterministic quality check."""

    check_name: str
    passed: bool
    expected: list[str]
    actual: list[str]
    details: str | None = None


class DeterministicEvaluation(BaseModel):
    """Collection of deterministic translation checks."""

    checks: list[DeterministicCheckResult]

    @property
    def passed(self) -> bool:
        return all(check.passed for check in self.checks)


class DeterministicEvaluator:
    """Performs objective checks against source and translation."""

    NUMBER_PATTERN = r"\b\d+(?:[.,]\d+)*\b"

    def evaluate(
        self,
        source_text: str,
        translated_text: str,
    ) -> DeterministicEvaluation:
        checks = [
            self.check_numbers(
                source_text,
                translated_text,
            ),
        ]

        return DeterministicEvaluation(checks=checks)

    def check_numbers(
        self,
        source_text: str,
        translated_text: str,
    ) -> DeterministicCheckResult:
        expected = re.findall(
            self.NUMBER_PATTERN,
            source_text,
        )

        actual = re.findall(
            self.NUMBER_PATTERN,
            translated_text,
        )

        passed = sorted(expected) == sorted(actual)

        return DeterministicCheckResult(
            check_name="number_preservation",
            passed=passed,
            expected=expected,
            actual=actual,
            details=(
                "All numeric values from the source "
                "were preserved."
                if passed
                else "Numeric values differ between "
                "source and translation."
            ),
        )