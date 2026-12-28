# AGENTS.md

## 1. Project Overview

This project is a Python web information extraction tool named `web-info-extractor`.

The main goal is to extract useful information from a webpage based on its URL.

The tool should provide the following functions:

- Fetch webpage HTML using the `requests` package.
- Parse HTML using `beautifulsoup4`.
- Extract the webpage title.
- Extract valid HTTP and HTTPS hyperlinks.
- Convert relative URLs into absolute URLs.
- Remove duplicate links while preserving their original order.
- Handle missing titles, invalid links, and HTTP request failures.

## 2. Development Tools

The project uses the following tools:

- Python: Main programming language.
- uv: Python project and dependency management.
- requests: HTTP requests.
- beautifulsoup4: HTML parsing.
- pytest: Automated testing.
- pytest-cov: Test coverage analysis.
- Ruff: Code linting and formatting.
- pre-commit: Automated checks before Git commits.

## 3. Project Structure

The project follows the `src` layout:

- `src/web_info_extractor/`: Main application package.
- `tests/`: Automated tests.
- `pyproject.toml`: Project configuration and dependencies.
- `uv.lock`: Locked dependency versions.
- `AGENTS.md`: Project-level instructions for Coding Agents.

## 4. Coding Standards

- Use clear and meaningful variable and function names.
- Follow Python conventions and use four spaces for indentation.
- Keep functions focused on a single responsibility.
- Add type hints where appropriate.
- Add useful docstrings to public functions and classes.
- Handle exceptions explicitly.
- Avoid unnecessary dependencies and overly complicated designs.
- Keep the core business code concise.

## 5. Coding Agent Requirements

- Read this file before modifying project code.
- Follow the existing project structure and coding conventions.
- Use `requests` and `beautifulsoup4` in the actual implementation.
- Do not introduce unnecessary third-party packages.
- Do not fabricate test results or command outputs.
- Do not claim that tests or quality checks pass without actually running them.
- Explain important implementation decisions.
- Keep changes focused on the assignment requirements.
- Preserve existing Git history and do not rewrite commits.
- Ask for clarification before making destructive changes.
## 6. Verification Workflow

Before completing a change, run the following checks:

1. Run automated tests:
   `uv run pytest --cov=web_info_extractor --cov-branch --cov-report=term-missing`
2. Check code quality:
   `uv run ruff check .`
3. Check formatting:
   `uv run ruff format --check .`
4. Run pre-commit hooks:
   `uv run pre-commit run --all-files`

All tests and checks must pass before changes are considered complete.
Keep test coverage high and add tests for new behavior and error handling.
