import csv
import json
from pathlib import Path

from src.runner.models import TranslationResult


class BenchmarkReportWriter:
    """Writes benchmark results to JSON and CSV files."""

    FIELDNAMES = tuple(TranslationResult.model_fields.keys())

    def write_json(
        self,
        results: list[TranslationResult],
        file_path: str | Path,
    ) -> Path:
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary_path = path.with_name(f".{path.name}.tmp")

        payload = [
            result.model_dump(mode="json")
            for result in results
        ]
        temporary_path.write_text(
            json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        temporary_path.replace(path)
        return path

    def write_csv(
        self,
        results: list[TranslationResult],
        file_path: str | Path,
    ) -> Path:
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary_path = path.with_name(f".{path.name}.tmp")

        with temporary_path.open(
            "w",
            encoding="utf-8",
            newline="",
        ) as file:
            writer = csv.DictWriter(
                file,
                fieldnames=self.FIELDNAMES,
                extrasaction="ignore",
            )
            writer.writeheader()
            for result in results:
                writer.writerow(result.model_dump(mode="json"))

        temporary_path.replace(path)
        return path
