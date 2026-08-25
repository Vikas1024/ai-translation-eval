from src.dataset.loader import DatasetLoader
from src.providers.mock import MockTranslationProvider
from src.runner.benchmark import BenchmarkRunner
from src.runner.models import TranslationResult


def test_runner_executes_single_test_case():
    loader = DatasetLoader()

    test_cases = loader.load_json(
        "datasets/benchmark/sample_hi_en.json"
    )

    provider = MockTranslationProvider()

    runner = BenchmarkRunner(
        provider=provider,
        provider_name="mock",
        model_name="mock-v1",
    )

    result = runner.run_test_case(test_cases[0])

    assert isinstance(result, TranslationResult)
    assert result.test_case_id == "HI_EN_001"
    assert result.provider == "mock"
    assert result.model == "mock-v1"
    assert result.status == "success"
    assert result.translated_text == "[en] मुझे कल सुबह दस बजे दिल्ली जाना है।"
    assert result.latency_ms is not None
    assert result.error is None


def test_runner_executes_entire_dataset():
    loader = DatasetLoader()

    test_cases = loader.load_json(
        "datasets/benchmark/sample_hi_en.json"
    )

    runner = BenchmarkRunner(
        provider=MockTranslationProvider(),
        provider_name="mock",
        model_name="mock-v1",
    )

    results = runner.run(test_cases)

    assert len(results) == 3
    assert all(
        isinstance(result, TranslationResult)
        for result in results
    )
    assert all(
        result.status == "success"
        for result in results
    )