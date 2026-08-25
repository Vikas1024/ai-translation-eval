from src.evaluators.deterministic import DeterministicEvaluator


def test_numbers_are_preserved():
    evaluator = DeterministicEvaluator()

    result = evaluator.check_numbers(
        source_text="The price is 5000 rupees.",
        translated_text="The price is 5000 rupees.",
    )

    assert result.passed is True
    assert result.expected == ["5000"]
    assert result.actual == ["5000"]


def test_number_change_is_detected():
    evaluator = DeterministicEvaluator()

    result = evaluator.check_numbers(
        source_text="The price is 5000 rupees.",
        translated_text="The price is 500 rupees.",
    )

    assert result.passed is False
    assert result.expected == ["5000"]
    assert result.actual == ["500"]


def test_multiple_numbers_are_checked():
    evaluator = DeterministicEvaluator()

    result = evaluator.check_numbers(
        source_text="The order contains 5 items costing 2500 rupees.",
        translated_text="The order contains 5 items costing 2500 rupees.",
    )

    assert result.passed is True


def test_full_deterministic_evaluation():
    evaluator = DeterministicEvaluator()

    result = evaluator.evaluate(
        source_text="The price is 5000 rupees.",
        translated_text="The price is 5000 rupees.",
    )

    assert len(result.checks) == 1
    assert result.passed is True