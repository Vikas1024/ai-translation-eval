from datetime import datetime, timezone

from pydantic import BaseModel, Field


class TranslationResult(BaseModel):
    """Result produced by a translation provider."""

    test_case_id: str
    provider: str
    model: str | None = None

    source_language: str
    target_language: str
    source_text: str
    reference_translation: str | None = None

    translated_text: str

    status: str = "success"
    latency_ms: float | None = None
    error: str | None = None

    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )