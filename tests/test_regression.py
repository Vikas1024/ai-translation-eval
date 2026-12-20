from pathlib import Path

import pytest

from src.evaluators.models import EvaluationDimension, EvaluationResult
from src.regression.baseline import BaselineStore, EvaluationBaseline
from src.regression.comparator import RegressionComparator
from src.regression.detector import RegressionDetector


def evaluation(score: int) -> EvaluationResult:
    dimension = EvaluationDimension(
        score=score,
        reason=f"Score {score} from test fixture.",
    )
    return EvaluationResult(
        semantic_accuracy=dimension,
        completeness=dimension,
        intent_preservation=dimension,
        context=dimension,
        fluency=dimension,
    )


def test_comparator_detects_score_drops_at_threshold():
    regressions = RegressionComparator().compare(
        evaluation(5),
        evaluation(4),
        threshold=1,
    )

    assert len(regressions) == 5
    assert all(item.drop == 1 for item in regressions)


def test_comparator_ignores_drops_below_threshold():
    regressions = RegressionComparator().compare(
        evaluation(5),
        evaluation(4),
        threshold=2,
    )

    assert regressions == []


@pytest.mark.parametrize("threshold", [0, 5, -1])
def test_comparator_rejects_invalid_threshold(threshold: int):
    with pytest.raises(ValueError, match="threshold"):
        RegressionComparator().compare(
            evaluation(5),
            evaluation(4),
            threshold=threshold,
        )


def test_baseline_store_round_trip(tmp_path: Path):
    path = tmp_path / "baselines" / "baseline.json"
    baseline = EvaluationBaseline(
        provider="mock",
        model="mock-v1",
        results={"CASE_001": evaluation(5)},
    )

    store = BaselineStore()
    store.save(path, baseline)
    loaded = store.load(path)

    assert loaded.provider == "mock"
    assert loaded.model == "mock-v1"
    assert loaded.results["CASE_001"].fluency.score == 5


def test_baseline_store_rejects_missing_file(tmp_path: Path):
    with pytest.raises(FileNotFoundError):
        BaselineStore().load(tmp_path / "missing.json")


def test_detector_reports_regressions_and_dataset_coverage_changes():
    baseline = EvaluationBaseline(
        provider="mock",
        results={
            "CASE_001": evaluation(5),
            "CASE_002": evaluation(4),
        },
    )
    current = EvaluationBaseline(
        provider="mock",
        results={
            "CASE_001": evaluation(3),
            "CASE_003": evaluation(5),
        },
    )

    report = RegressionDetector(threshold=2).detect(baseline, current)

    assert report.has_regressions is True
    assert report.missing_case_ids == ["CASE_002"]
    assert report.new_case_ids == ["CASE_003"]
    assert len(report.findings) == 5
    assert all(finding.test_case_id == "CASE_001" for finding in report.findings)
    assert all(finding.drop == 2 for finding in report.findings)


def test_detector_reports_clean_comparison():
    baseline = EvaluationBaseline(
        provider="mock",
        results={"CASE_001": evaluation(4)},
    )
    current = EvaluationBaseline(
        provider="mock",
        results={"CASE_001": evaluation(5)},
    )

    report = RegressionDetector(threshold=1).detect(baseline, current)

    assert report.has_regressions is False
    assert report.findings == []
    assert report.missing_case_ids == []
