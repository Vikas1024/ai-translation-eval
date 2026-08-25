from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class TranslationTestCase(BaseModel):
    """Represents a single translation evaluation test case."""

    model_config = ConfigDict(extra="forbid")

    test_case_id: str = Field(min_length=1)
    source_language: str = Field(min_length=2)
    target_language: str = Field(min_length=2)
    source_text: str = Field(min_length=1)
    reference_translation: str | None = None

    domain: str | None = None
    scenario: str | None = None
    difficulty: str | None = None

    metadata: dict[str, Any] = Field(default_factory=dict)