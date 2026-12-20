import re
from dataclasses import dataclass

from src.dataset.models import TranslationTestCase


@dataclass(frozen=True)
class DatasetValidationResult:
    """Dataset-level validation outcome."""

    valid: bool
    errors: tuple[str, ...]


class DatasetValidator:
    """Checks dataset invariants that apply across multiple test cases."""

    LANGUAGE_CODE = re.compile(r"^[a-z]{2,3}(?:-[a-z0-9]{2,8})*$", re.IGNORECASE)

    def validate(
        self,
        test_cases: list[TranslationTestCase],
    ) -> DatasetValidationResult:
        errors: list[str] = []

        if not test_cases:
            errors.append("dataset must contain at least one test case")
            return DatasetValidationResult(valid=False, errors=tuple(errors))

        seen_ids: set[str] = set()

        for index, test_case in enumerate(test_cases):
            location = f"case {index + 1} ({test_case.test_case_id})"

            if test_case.test_case_id in seen_ids:
                errors.append(
                    f"{location}: duplicate test_case_id "
                    f"{test_case.test_case_id!r}"
                )
            seen_ids.add(test_case.test_case_id)

            source_language = test_case.source_language.strip().replace("_", "-")
            target_language = test_case.target_language.strip().replace("_", "-")

            if not self.LANGUAGE_CODE.fullmatch(source_language):
                errors.append(
                    f"{location}: invalid source language code "
                    f"{test_case.source_language!r}"
                )

            if not self.LANGUAGE_CODE.fullmatch(target_language):
                errors.append(
                    f"{location}: invalid target language code "
                    f"{test_case.target_language!r}"
                )

            if source_language.casefold() == target_language.casefold():
                errors.append(
                    f"{location}: source and target languages must differ"
                )

            if not test_case.source_text.strip():
                errors.append(f"{location}: source_text must not be blank")

            if (
                test_case.reference_translation is not None
                and not test_case.reference_translation.strip()
            ):
                errors.append(
                    f"{location}: reference_translation must not be blank "
                    "when provided"
                )

        return DatasetValidationResult(
            valid=not errors,
            errors=tuple(errors),
        )
