import json
from pathlib import Path

from src.dataset.models import TranslationTestCase


class DatasetLoader:
    """Loads and validates translation evaluation datasets."""

    def load_json(self, file_path: str | Path) -> list[TranslationTestCase]:
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"Dataset not found: {path}")

        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("Dataset must contain a JSON array.")

        return [
            TranslationTestCase.model_validate(item)
            for item in data
        ]