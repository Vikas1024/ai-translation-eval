from src.evaluators.llm.prompt import (
    SYSTEM_PROMPT,
    build_evaluation_prompt,
)
from src.runner.models import TranslationResult


def create_translation_result():
    return TranslationResult(
        test_case_id="HI_EN_001",
        provider="mock",
        model="mock-v1",
        source_language="hi",
        target_language="en",
        source_text="नमस्ते",
        reference_translation="Hello",
        translated_text="Hello",
    )


def test_system_prompt_contains_evaluation_instructions():
    assert "translation quality evaluator" in SYSTEM_PROMPT
    assert "semantic" in SYSTEM_PROMPT
    assert "fluency" in SYSTEM_PROMPT
    assert "JSON" in SYSTEM_PROMPT


def test_evaluation_prompt_contains_translation_data():
    prompt = build_evaluation_prompt(
        create_translation_result()
    )

    assert "HI_EN_001" not in prompt
    assert "नमस्ते" in prompt
    assert "Hello" in prompt
    assert "semantic_accuracy" in prompt
    assert "completeness" in prompt
    assert "intent_preservation" in prompt
    assert "context" in prompt
    assert "fluency" in prompt


def test_prompt_handles_missing_reference_translation():
    result = create_translation_result()
    result.reference_translation = None

    prompt = build_evaluation_prompt(result)

    assert "No reference translation available." in prompt