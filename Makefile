PYTHON ?= python3
VENV_DIR ?= .venv
VENV_PYTHON := $(VENV_DIR)/bin/python
VENV_PIP := $(VENV_DIR)/bin/pip

RUFF := $(VENV_DIR)/bin/ruff
MYPY := $(VENV_DIR)/bin/mypy
PYTEST := $(VENV_DIR)/bin/pytest

SRC_DIR := src
TEST_DIR := tests
SCRIPTS_DIR := scripts

.PHONY: help venv install run check-requirements typecheck lint format format-check test check clean

help:
	@echo "Available targets:"
	@echo "  make venv              - create virtual environment in .venv"
	@echo "  make install           - install dependencies into .venv"
	@echo "  make run               - run demo application using project environment"
	@echo "  make check-requirements- check imports in src/ against requirements.txt"
	@echo "  make typecheck         - run static type checks"
	@echo "  make lint              - run style checks"
	@echo "  make format            - autoformat source files"
	@echo "  make format-check      - verify formatting without changing files"
	@echo "  make test              - run tests"
	@echo "  make check             - run all checks: requirements, typing, lint, tests"
	@echo "  make clean             - remove caches and local artifacts"

$(VENV_PYTHON):
	$(PYTHON) -m venv $(VENV_DIR)

$(VENV_DIR)/.deps-installed: requirements.txt requirements-dev.txt | $(VENV_PYTHON)
	$(VENV_PIP) install --upgrade pip
	$(VENV_PIP) install -r requirements-dev.txt
	touch $(VENV_DIR)/.deps-installed

venv: $(VENV_PYTHON)

install: $(VENV_DIR)/.deps-installed

run: install
	$(VENV_PYTHON) $(SRC_DIR)/app.py

check-requirements: install
	$(VENV_PYTHON) $(SCRIPTS_DIR)/check_requirements.py --source-dir $(SRC_DIR) --requirements requirements.txt

typecheck: install
	$(MYPY) $(SRC_DIR)

lint: install
	$(RUFF) check $(SRC_DIR) $(TEST_DIR) $(SCRIPTS_DIR)

format: install
	$(RUFF) format $(SRC_DIR) $(TEST_DIR) $(SCRIPTS_DIR)

format-check: install
	$(RUFF) format --check $(SRC_DIR) $(TEST_DIR) $(SCRIPTS_DIR)

test: install
	PYTHONPATH=$(SRC_DIR) $(PYTEST) -q

check: check-requirements typecheck lint test

clean:
	rm -rf $(VENV_DIR) .pytest_cache .mypy_cache .ruff_cache
	find . -type d -name "__pycache__" -prune -exec rm -rf {} +
