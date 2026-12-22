# ADR-006: Synchronous SQLAlchemy 2.0 with `psycopg` 3

- **Status**: Accepted
- **Date**: 2026-12-22

## Context
When pairing FastAPI with SQLAlchemy 2.0 and PostgreSQL, teams must choose between synchronous database I/O (`Session` + `psycopg` 3) and asynchronous database I/O (`AsyncSession` + `asyncpg`).

## Decision
Use **synchronous SQLAlchemy 2.0** with the **`psycopg` (v3)** driver, keeping all database access behind repository ports (`application/ports/`).

## Alternatives Considered
1. **Asynchronous SQLAlchemy 2.0 (`AsyncSession` + `asyncpg`)**: Avoids threadpool dispatch for DB queries under high concurrency, but introduces async Alembic configurations, `pytest-asyncio`, and subtle `MissingGreenlet` / detached-instance pitfalls when learning ORM mechanics.

## Trade-offs & Practical Consequences
- **Positive**: Clearer stack traces, straightforward `Session` lifecycle and explicit transaction boundaries (`commit()` / `rollback()`), simpler Alembic `env.py`, and zero async fixture boilerplate in `pytest`. FastAPI automatically runs synchronous `def` endpoints in its worker threadpool without blocking the event loop.
- **Negative / Constraint**: Lower maximum connection concurrency than pure async I/O under thousands of simultaneous idle queries—a non-issue for a single-lab decision-support backend. Because DB access stays behind repository ports, migrating specific paths to async later remains possible without changing `domain/`.
