.PHONY: install dev test lint format typecheck check clean

# Install all dependencies (including dev tools)
install:
	uv sync

# Run FastAPI dev server with Uvicorn
dev:
	uv run uvicorn main:app --reload

# Run pytest suite
test:
	uv run pytest -v

# Run Ruff linter (and auto-fix safe issues)
lint:
	uv run ruff check --fix .

# Format code with Ruff
format:
	uv run ruff format .

# Run static type checker (swap `mypy src tests` for `pyright` if preferred)
typecheck:
	uv run mypy .

# Run formatting, linting, type checking, and tests in one command
check: format lint typecheck test

# Remove temporary cache directories
clean:
	rm -rf .pytest_cache .mypy_cache .ruff_cache __pycache__
