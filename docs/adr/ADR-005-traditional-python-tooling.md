# ADR-005: Traditional Python Tooling (`venv`, `pip`, `pip-tools`, `pytest`)

- **Status**: Accepted
- **Date**: 2026-12-22

## Context
As a curriculum-focused portfolio project, understanding every layer of Python dependency resolution, environment isolation, and testing mechanics is as important as shipping features. Modern all-in-one tools (`uv`, `ruff`, `mypy`) automate and accelerate workflows, but can obscure what `pip`, `requirements.txt`, and lockfiles are actually doing underneath.

## Decision
Start with the traditional Python workflow:
- **`python -m venv .venv`** for virtual environment isolation.
- **`pip`** + **`pip-tools`** (`pip-compile` from `requirements.in` and `requirements-dev.in`) to produce pinned, reproducible `requirements.txt` and `requirements-dev.txt` lockfiles.
- **`pytest`** for automated unit and integration tests.
- Defer `uv`, `ruff`, and `mypy` until core packaging and architectural fundamentals are solid.

## Alternatives Considered
1. **`uv` + `ruff` + `mypy` from day one**: Faster installs and automated linting/type-checking, but adds extra tooling layers before core packaging concepts are internalized.
2. **`poetry`**: Bundles env management and packaging into one opinionated tool.

## Trade-offs & Practical Consequences
- **Positive**: Transparent dependency workflow—you directly see how `venv` isolates `site-packages`, how `pip-compile` separates direct dependencies (`.in`) from transitive pinned dependencies (`.txt`), and how `pytest` discovers and runs tests. Migrating to `uv` or adding `ruff`/`mypy` later is straightforward.
- **Negative / Constraint**: Without automated linting/type-checking in CI early on, we rely on disciplined code style, explicit type annotations, and thorough `pytest` coverage during reviews.
