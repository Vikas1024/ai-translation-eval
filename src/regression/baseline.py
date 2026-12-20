from pathlib import Path

from pydantic import BaseModel, Field

from src.evaluators.models import EvaluationResult


class EvaluationBaseline(BaseModel):
    """Versionable collection of per-case evaluation results."""

    provider: str = Field(min_length=1)
    model: str | None = None
    results: dict[str, EvaluationResult] = Field(default_factory=dict)


class BaselineStore:
    """Reads and writes evaluation baselines as validated JSON."""

    def load(self, file_path: str | Path) -> EvaluationBaseline:
        path = Path(file_path)
        if not path.is_file():
            raise FileNotFoundError(f"Baseline not found: {path}")

        return EvaluationBaseline.model_validate_json(
            path.read_text(encoding="utf-8")
        )

    def save(
        self,
        file_path: str | Path,
        baseline: EvaluationBaseline,
    ) -> None:
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        temporary_path = path.with_name(f".{path.name}.tmp")
        temporary_path.write_text(
            baseline.model_dump_json(indent=2),
            encoding="utf-8",
        )
        temporary_path.replace(path)
