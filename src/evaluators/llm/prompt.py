from src.runner.models import TranslationResult


SYSTEM_PROMPT = """
You are a professional multilingual translation quality evaluator.

Evaluate the candidate translation against the source text.

Do not reward literal similarity if the semantic meaning is incorrect.
Consider semantic accuracy, completeness, intent preservation,
context, and fluency.

Return ONLY valid JSON matching the required evaluation schema.

Scoring:
1 = Very poor
2 = Poor
3 = Acceptable
4 = Good
5 = Excellent
""".strip()


def build_evaluation_prompt(
    result: TranslationResult,
) -> str:
    reference = (
        result.reference_translation
        if result.reference_translation
        else "No reference translation available."
    )

    return f"""
Evaluate the following translation.

Source language: {result.source_language}
Target language: {result.target_language}

Source text:
{result.source_text}

Reference translation:
{reference}

Candidate translation:
{result.translated_text}

Evaluate these dimensions independently:

1. semantic_accuracy
2. completeness
3. intent_preservation
4. context
5. fluency

For every dimension provide:
- score: integer from 1 to 5
- reason: concise explanation

Return JSON with exactly this structure:

{{
  "semantic_accuracy": {{
    "score": 1,
    "reason": "..."
  }},
  "completeness": {{
    "score": 1,
    "reason": "..."
  }},
  "intent_preservation": {{
    "score": 1,
    "reason": "..."
  }},
  "context": {{
    "score": 1,
    "reason": "..."
  }},
  "fluency": {{
    "score": 1,
    "reason": "..."
  }}
}}
""".strip()