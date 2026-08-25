import time

from src.dataset.models import TranslationTestCase
from src.providers.base import TranslationProvider
from src.runner.models import TranslationResult


class BenchmarkRunner:
    """Executes translation test cases against a provider."""

    def __init__(
        self,
        provider: TranslationProvider,
        provider_name: str,
        model_name: str | None = None,
    ):
        self.provider = provider
        self.provider_name = provider_name
        self.model_name = model_name

    def run_test_case(
        self,
        test_case: TranslationTestCase,
    ) -> TranslationResult:

        start_time = time.perf_counter()

        try:
            translated_text = self.provider.translate(
                text=test_case.source_text,
                source_language=test_case.source_language,
                target_language=test_case.target_language,
            )

            latency_ms = (time.perf_counter() - start_time) * 1000

            return TranslationResult(
                test_case_id=test_case.test_case_id,
                provider=self.provider_name,
                model=self.model_name,
                source_language=test_case.source_language,
                target_language=test_case.target_language,
                source_text=test_case.source_text,
                reference_translation=test_case.reference_translation,
                translated_text=translated_text,
                status="success",
                latency_ms=latency_ms,
            )

        except Exception as exc:
            latency_ms = (time.perf_counter() - start_time) * 1000

            return TranslationResult(
                test_case_id=test_case.test_case_id,
                provider=self.provider_name,
                model=self.model_name,
                source_language=test_case.source_language,
                target_language=test_case.target_language,
                source_text=test_case.source_text,
                reference_translation=test_case.reference_translation,
                translated_text="",
                status="failed",
                latency_ms=latency_ms,
                error=str(exc),
            )

    def run(
        self,
        test_cases: list[TranslationTestCase],
    ) -> list[TranslationResult]:

        return [
            self.run_test_case(test_case)
            for test_case in test_cases
        ]