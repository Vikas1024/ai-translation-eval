import pytest

from src.dataset.models import TranslationTestCase
from src.dataset.validator import DatasetValidator


def make_case(
    case_id: str = "CASE_001",
    source_language: str = "hi",
    target_language: str = "en",
    source_text: str = "नमस्ते",
    reference_translation: str | None = "Hello",
) -> TranslationTestCase:
    return TranslationTestCase(
        test_case_id=case_id,
        source_language=source_language,
        target_language=target_language,
        source_text=source_text,
        reference_translation=reference_translation,
    )


def test_valid_dataset_passes():
    result = DatasetValidator().validate(
        [make_case(), make_case(case_id="CASE_002")]
    )

    assert result.valid is True
    assert result.errors == ()


def test_empty_dataset_is_rejected():
    result = DatasetValidator().validate([])

    assert result.valid is False
    assert "dataset must contain at least one test case" in result.errors


def test_duplicate_case_ids_are_rejected():
    result = DatasetValidator().validate(
        [make_case(), make_case(source_text="दूसरा वाक्य")]
    )

    assert result.valid is False
    assert any("duplicate test_case_id" in error for error in result.errors)


def test_identical_source_and_target_languages_are_rejected():
    result = DatasetValidator().validate(
        [make_case(source_language="en", target_language="en")]
    )

    assert result.valid is False
    assert any("languages must differ" in error for error in result.errors)


@pytest.mark.parametrize("language", ["", "english", "h@"])
def test_invalid_language_codes_are_rejected(language: str):
    result = DatasetValidator().validate(
        [make_case(source_language=language)]
    )

    assert result.valid is False
    assert any("invalid source language code" in error for error in result.errors)


def test_blank_source_text_is_rejected():
    result = DatasetValidator().validate([make_case(source_text="   ")])

    assert result.valid is False
    assert any("source_text must not be blank" in error for error in result.errors)


def test_blank_reference_translation_is_rejected():
    result = DatasetValidator().validate(
        [make_case(reference_translation="  ")]
    )

    assert result.valid is False
    assert any("reference_translation must not be blank" in error for error in result.errors)


def test_language_code_underscore_is_normalized():
    result = DatasetValidator().validate(
        [make_case(source_language="zh_Hans", target_language="en")]
    )

    assert result.valid is True
