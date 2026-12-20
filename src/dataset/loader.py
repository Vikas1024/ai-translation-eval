import json
from pathlib import Path

from src.dataset.models import TranslationTestCase
from src.dataset.validator import DatasetValidator


class DatasetLoader:
    """Loads JSON translation datasets and validates dataset-level invariants."""

    def load_json(self, file_path: str | Path) -> list[TranslationTestCase]:
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"Dataset not found: {path}")

        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("Dataset must contain a JSON array.")

        test_cases = [
            TranslationTestCase.model_validate(item)
            for item in data
        ]
        validation = DatasetValidator().validate(test_cases)

        if not validation.valid:
            details = "; ".join(validation.errors)
            raise ValueError(f"Invalid dataset: {details}")

        return test_cases
