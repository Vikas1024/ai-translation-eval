import csv
import json
from pathlib import Path

from src.reporting.report import BenchmarkReportWriter
from src.runner.models import TranslationResult


def make_result() -> TranslationResult:
    return TranslationResult(
        test_case_id="CASE_001",
        provider="mock",
        model="mock-v1",
        source_language="hi",
        target_language="en",
        source_text="नमस्ते",
        reference_translation="Hello",
        translated_text="Hello",
        status="success",
        latency_ms=12.5,
    )


def test_json_report_contains_serialized_results(tmp_path: Path):
    path = tmp_path / "reports" / "benchmark.json"

    returned_path = BenchmarkReportWriter().write_json(
        [make_result()],
        path,
    )

    payload = json.loads(path.read_text(encoding="utf-8"))
    assert returned_path == path
    assert payload[0]["test_case_id"] == "CASE_001"
    assert payload[0]["provider"] == "mock"
    assert payload[0]["latency_ms"] == 12.5
    assert isinstance(payload[0]["timestamp"], str)


def test_csv_report_contains_result_rows(tmp_path: Path):
    path = tmp_path / "benchmark.csv"

    BenchmarkReportWriter().write_csv([make_result()], path)

    with path.open("r", encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))

    assert len(rows) == 1
    assert rows[0]["test_case_id"] == "CASE_001"
    assert rows[0]["translated_text"] == "Hello"
    assert rows[0]["status"] == "success"


def test_empty_report_is_written_with_headers(tmp_path: Path):
    path = tmp_path / "empty.csv"

    BenchmarkReportWriter().write_csv([], path)

    with path.open("r", encoding="utf-8", newline="") as file:
        rows = list(csv.reader(file))

    assert len(rows) == 1
    assert "test_case_id" in rows[0]
