import pytest
from pydantic import ValidationError

from src.dataset.loader import DatasetLoader
from src.dataset.models import TranslationTestCase


def test_translation_test_case_creation():
    test_case = TranslationTestCase(
        test_case_id="HI_EN_001",
        source_language="hi",
        target_language="en",
        source_text="मुझे कल सुबह दस बजे दिल्ली जाना है।",
        reference_translation="I need to go to Delhi tomorrow at 10 AM.",
        domain="general",
        scenario="travel",
        difficulty="medium",
    )

    assert test_case.test_case_id == "HI_EN_001"
    assert test_case.source_language == "hi"
    assert test_case.target_language == "en"
    assert test_case.reference_translation is not None


def test_reference_translation_is_optional():
    test_case = TranslationTestCase(
        test_case_id="HI_EN_002",
        source_language="hi",
        target_language="en",
        source_text="नमस्ते",
    )

    assert test_case.reference_translation is None


def test_empty_source_text_is_rejected():
    with pytest.raises(ValidationError):
        TranslationTestCase(
            test_case_id="HI_EN_003",
            source_language="hi",
            target_language="en",
            source_text="",
        )


def test_unknown_fields_are_rejected():
    with pytest.raises(ValidationError):
        TranslationTestCase(
            test_case_id="HI_EN_004",
            source_language="hi",
            target_language="en",
            source_text="नमस्ते",
            unexpected_field="should fail",
        )


def test_json_dataset_loading():
    loader = DatasetLoader()

    test_cases = loader.load_json(
        "datasets/benchmark/sample_hi_en.json"
    )

    assert len(test_cases) == 3
    assert test_cases[0].test_case_id == "HI_EN_001"
    assert test_cases[0].source_language == "hi"
    assert test_cases[0].target_language == "en"