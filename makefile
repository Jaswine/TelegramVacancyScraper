# Makefile

# Phony targets
.PHONY: help setup install \
        run-api \
        clean


# Set the default goal to 'help' to list available commands
.DEFAULT_GOAL := help

# Help
help:
	@echo "Available Make Commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "  %-20s %s\n", $$1, $$2}' | \
		sort


# === ENVIRONMENT AND DEPENDENCIES ===

setup: ## Setting up virtual environment
	@echo "🚀  Setting up virtual environment..."
	python3 -m venv .venv
	@echo "🚀  Installing pre-commit and activating git hooks..."
	. .venv/bin/activate && pip install pre-commit && pre-commit install
	@echo "✅  Environment is set up. Activate with: source .venv/bin/activate"

install-back: ## Install backend dependencies
	@echo "🚀  Installing backend dependencies"
	. .venv/bin/activate && python -m pip install --upgrade pip
	. .venv/bin/activate && python -m pip install --upgrade poetry
	. .venv/bin/activate && poetry install --no-interaction --no-ansi --no-root
	@echo "✅  Backend dependencies installed."

install-front:  ## Install frontend dependencies
	@echo "🚀  Installing frontend dependencies"
	npm --prefix front install
	@echo "✅  Frontend dependencies installed."


# === RUN APPS ===

run-api:  ## Running api
	@echo "🚀  Starting Api..."
	@bash -c 'set -a; source .env; set +a; PYTHONPATH=src uvicorn src.main:app --host 0.0.0.0 --port 8100 --reload'

run-front:  ## Running frontend
	@echo "🚀  Starting Frontend..."
	npm --prefix front run dev
	npm --prefix front install axios

run-all:  ## Running api and frontend together
	@$(MAKE) -j2 run-api run-front


# === CLEANING ===

clean: ## Remove all temporary Python files
	@echo "🦄  Cleaning up..."
	@find . -type d -name "__pycache__" -exec rm -r {} +
	@find . -type d -name ".pytest_cache" -exec rm -r {} +
	@find . -type d -name ".mypy_cache" -exec rm -r {} +
	@find . -type f -name "*.pyc" -delete
