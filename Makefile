VENV := .venv

PYTHON := $(VENV)/bin/python
PIP := $(VENV)/bin/pip
PYTEST := $(VENV)/bin/pytest

.PHONY: setup install test test-integration test-cov lint format clean

$(VENV)/bin/activate:
	python3 -m venv $(VENV)
	$(PYTHON) -m pip install --upgrade pip

setup: $(VENV)/bin/activate

install: setup
	$(PIP) install -r requirements.txt

test:
	$(PYTEST) tests -m "not integration"

test-integration:
	$(PYTEST) tests/integration -m integration -v

test-cov:
	$(PYTEST) --cov=src --cov-report=term-missing

lint:
	$(VENV)/bin/ruff check .

format:
	$(VENV)/bin/black .

clean:
	rm -rf $(VENV) .pytest_cache .coverage htmlcov