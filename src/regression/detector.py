from pydantic import BaseModel, Field

from src.regression.baseline import EvaluationBaseline
from src.regression.comparator import RegressionComparator, DimensionRegression


class RegressionFinding(BaseModel):
    """A score drop detected for one case and one dimension."""

    test_case_id: str
    dimension: str
    baseline_score: int = Field(ge=1, le=5)
    current_score: int = Field(ge=1, le=5)
    drop: int = Field(ge=1, le=4)


class RegressionReport(BaseModel):
    """Regression findings and coverage differences between two baselines."""

    findings: list[RegressionFinding] = Field(default_factory=list)
    missing_case_ids: list[str] = Field(default_factory=list)
    new_case_ids: list[str] = Field(default_factory=list)

    @property
    def has_regressions(self) -> bool:
        return bool(self.findings or self.missing_case_ids)


class RegressionDetector:
    """Detects per-dimension score drops and missing baseline cases."""

    def __init__(self, threshold: int = 1):
        self.comparator = RegressionComparator()
        self.threshold = threshold
        # Validate the configured threshold once at construction time.
        self.comparator.compare if 1 <= threshold <= 4 else self._raise_threshold()

    @staticmethod
    def _raise_threshold() -> None:
        raise ValueError("threshold must be between 1 and 4")

    def detect(
        self,
        baseline: EvaluationBaseline,
        current: EvaluationBaseline,
    ) -> RegressionReport:
        findings: list[RegressionFinding] = []
        missing_case_ids: list[str] = []

        for case_id, baseline_result in baseline.results.items():
            current_result = current.results.get(case_id)
            if current_result is None:
                missing_case_ids.append(case_id)
                continue

            regressions: list[DimensionRegression] = self.comparator.compare(
                baseline_result,
                current_result,
                threshold=self.threshold,
            )
            findings.extend(
                RegressionFinding(
                    test_case_id=case_id,
                    dimension=item.dimension,
                    baseline_score=item.baseline_score,
                    current_score=item.current_score,
                    drop=item.drop,
                )
                for item in regressions
            )

        new_case_ids = sorted(set(current.results) - set(baseline.results))
        return RegressionReport(
            findings=findings,
            missing_case_ids=sorted(missing_case_ids),
            new_case_ids=new_case_ids,
        )
