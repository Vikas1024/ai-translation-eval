# AI Translation Evaluation

**Status: early-stage research and engineering prototype.** This repository explores a repeatable way to benchmark machine-translation outputs and evaluate translation quality. It is not yet a complete multi-provider evaluation platform.

## Current capabilities

- **Typed test cases:** Pydantic models define source/target languages, source text, optional reference translation, and case metadata.
- **Dataset loading and validation:** JSON datasets are checked for duplicate IDs, invalid language codes, identical source/target languages, blank text, and empty datasets.
- **Provider contract:** a common translation-provider interface separates the benchmark runner from a specific translation backend.
- **Mock provider:** deterministic test provider for exercising the benchmark pipeline without external credentials.
- **OpenAI translation adapter:** injectable OpenAI client for actual translation calls, with blank-input and empty-response guards.
- **Benchmark runner:** executes individual cases or a complete dataset and records provider, model, output, status, latency, and errors.
- **Deterministic checks:** current baseline verifies preservation of numeric values between source and translated text.
- **LLM-based evaluation:** an OpenAI-backed evaluator returns structured 1–5 scores for semantic accuracy, completeness, intent preservation, context, and fluency.
- **Judge aggregation:** combines multiple structured evaluations and reports mean, minimum, maximum, and variance per dimension.
- **Regression checks:** persists validated JSON baselines, compares per-case dimension scores, flags score drops above a configurable threshold, and reports missing or newly added cases.
- **Benchmark exports:** writes translation run results to UTF-8 JSON and CSV files using atomic file replacement.

## Architecture

```text
JSON benchmark dataset
        |
        v
DatasetLoader -> TranslationTestCase
        |
        v
BenchmarkRunner -> TranslationProvider
        |              |
        |              +-- MockTranslationProvider
        |              +-- Additional providers (planned)
        |
        v
TranslationResult
        |
        +--> DeterministicEvaluator
        |
        +--> OpenAIEvaluationProvider
        |        |
        |        v
        |    EvaluationResult
        |
        +--> EvaluationAggregator
                 |
                 v
          Aggregated dimension scores
```

## Quality dimensions

The current LLM evaluation schema contains five dimensions:

| Dimension | Evaluation focus |
|---|---|
| Semantic accuracy | Whether the translated meaning matches the source |
| Completeness | Whether relevant information is omitted or added |
| Intent preservation | Whether the speaker's purpose and tone are retained |
| Context | Whether domain and surrounding context are respected |
| Fluency | Whether the target-language output is natural and readable |

LLM-as-a-judge scores are model-generated assessments, not ground truth. They need calibration, multiple examples, human review, and agreement analysis before being used as release criteria.

## Quick start

Requirements: Python 3.10+ and pip.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
```

The existing unit tests use the mock translation provider and a fake OpenAI client. They do not require a live model API call.

To use the OpenAI evaluator in a separate integration workflow, configure an API key in the environment:

```bash
export OPENAI_API_KEY="..."
```

Do not commit API keys or other credentials.

## Example benchmark dataset

A small Hindi-to-English sample is available at:

`datasets/benchmark/sample_hi_en.json`

It includes source text, reference translations, language codes, and basic domain/scenario/difficulty metadata. The sample is a smoke-test dataset, not a statistically representative benchmark.

## Current limitations

The repository is intentionally marked as incomplete. The following areas are not implemented yet:

- More advanced dataset rules, such as terminology constraints, language-pair allowlists, and corpus-level coverage checks.
- Anthropic, Google, and additional translation-provider adapters.
- Broader language-pair and domain coverage.
- Human-annotated evaluation sets and judge calibration.
- Robust handling of provider rate limits, retries, token/cost usage, and transient failures.
- CI quality gates and reproducible benchmark artefacts.

The deterministic number check is a narrow invariant check. It does not assess semantic equivalence, grammar, terminology, or translation quality as a whole.

## Benchmark reports

Export the raw translation results after a benchmark run:

```python
from src.reporting.report import BenchmarkReportWriter

report_writer = BenchmarkReportWriter()
report_writer.write_json(results, "reports/latest.json")
report_writer.write_csv(results, "reports/latest.csv")
```

The report writer exports provider/model, source and target text, status, latency, timestamp, and error fields. Evaluation scores can be added to a later report schema; the current export represents translation execution results.

## Regression baselines

The regression layer is available as a Python API. Baselines are explicit JSON files, so they can be versioned alongside a benchmark dataset or stored as CI artefacts.

```python
from src.regression.baseline import BaselineStore, EvaluationBaseline
from src.regression.detector import RegressionDetector

store = BaselineStore()
baseline = EvaluationBaseline(
    provider="openai",
    model="gpt-5-mini",
    results={"CASE_001": previous_evaluation},
)
store.save("baselines/openai-gpt-5-mini.json", baseline)

loaded = store.load("baselines/openai-gpt-5-mini.json")
report = RegressionDetector(threshold=1).detect(loaded, current_baseline)

if report.has_regressions:
    raise SystemExit(f"Translation quality regression: {report.model_dump()}")
```

The detector reports a regression when any of the five dimension scores drops by at least the configured number of points. It also flags cases that disappeared from the current run. Newly added cases are reported separately and do not count as regressions.

## Planned engineering sequence

1. Complete dataset validation and clear schema/error reporting.
2. Define provider configuration and implement adapters behind the existing provider contract.
3. Add deterministic checks for placeholders, protected terms, URLs, units, and formatting.
4. Implement versioned baselines and regression comparison with configurable thresholds.
5. Add machine-readable and human-readable benchmark reports.
6. Expand language-pair/domain datasets and introduce human-reviewed reference cases.
7. Add CI checks and reproducible benchmark artefacts.

## Repository layout

```text
config/             Planned evaluation, language, and provider configuration
datasets/benchmark/ Sample benchmark datasets
src/dataset/        Dataset models and loader
src/providers/      Translation provider contract and mock implementation
src/runner/         Benchmark execution and result models
src/evaluators/     Deterministic and LLM-based evaluation
src/regression/     Planned baseline and regression modules
src/reporting/      Planned report generation
tests/              Unit and integration tests
```

## Research integrity

Do not compare providers using only a tiny sample or a single LLM judge. Keep dataset versions fixed, record model/provider versions and configuration, separate development and held-out cases, and retain raw outputs. Report limitations alongside scores. Treat human-reviewed references and adjudicated disagreements as essential evidence for meaningful quality claims.
