import json

from openai import OpenAI

from src.evaluators.base import EvaluationProvider
from src.evaluators.llm.prompt import (
    SYSTEM_PROMPT,
    build_evaluation_prompt,
)
from src.evaluators.models import EvaluationResult
from src.runner.models import TranslationResult


class OpenAIEvaluationProvider(EvaluationProvider):
    """OpenAI-backed translation quality evaluator."""

    def __init__(
        self,
        model: str = "gpt-5-mini",
        client: OpenAI | None = None,
    ):
        self.model = model
        self.client = client or OpenAI()

    def evaluate(
        self,
        result: TranslationResult,
    ) -> EvaluationResult:

        response = self.client.chat.completions.create(
            model=self.model,
            temperature=0,
            response_format={"type": "json_object"},
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT,
                },
                {
                    "role": "user",
                    "content": build_evaluation_prompt(result),
                },
            ],
        )

        content = response.choices[0].message.content

        if not content:
            raise ValueError(
                "OpenAI returned an empty evaluation response."
            )

        try:
            payload = json.loads(content)
        except json.JSONDecodeError as exc:
            raise ValueError(
                "OpenAI returned invalid JSON."
            ) from exc

        return EvaluationResult.model_validate(payload)