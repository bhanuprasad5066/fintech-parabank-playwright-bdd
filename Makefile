.PHONY: install lint format typecheck security test test-unit coverage pre-commit clean verify

PYTHON ?= python
PIP := $(PYTHON) -m pip

install:
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt
	$(PYTHON) -m playwright install --with-deps chromium

lint:
	$(PYTHON) -m ruff check .

format:
	$(PYTHON) -m ruff format .

typecheck:
	$(PYTHON) -m mypy config core

security:
	$(PYTHON) -m bandit -c pyproject.toml -r config core
	$(PYTHON) -m pip_audit -r requirements.txt

test:
	$(PYTHON) -m pytest

test-unit:
	$(PYTHON) -m pytest tests/unit

coverage:
	$(PYTHON) -m pytest --cov-report=term-missing --cov-report=html:reports/coverage

pre-commit:
	$(PYTHON) -m pre_commit run --all-files

verify: lint typecheck security test

clean:
	$(PYTHON) -c "import shutil; from pathlib import Path; [shutil.rmtree(p, ignore_errors=True) for p in (Path('.pytest_cache'), Path('.mypy_cache'), Path('.ruff_cache'), Path('htmlcov'), Path('reports'))]"
