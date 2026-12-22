# ADR-004: PostgreSQL, SQLAlchemy 2.0, Alembic & Immutable Baseline Snapshots

- **Status**: Accepted
- **Date**: 2026-12-22

## Context
Scientific reproducibility requires that a baseline protocol never silently change after experiments have been forked from it. Meanwhile, researchers need a production-realistic database that supports relational integrity, JSONB payloads for structured deltas, schema migrations, and potential vector search (`pgvector`) later.

## Decision
1. **Database & Tooling**: Use **PostgreSQL** via **Docker Compose** (persisted in a Docker named volume) from day one, accessed through **SQLAlchemy 2.0** with **Alembic** for schema migrations.
2. **Versioning Model**: Store **Baseline Protocols as immutable versioned snapshots** (`protocol_id` + `version` / `baseline_version_id`). Store **Experimental Variations as explicit deltas** (structured operations/overrides on steps, parameters, or resources) linked via foreign key to `baseline_version_id`.

## Alternatives Considered
1. **SQLite first, PostgreSQL later**: Zero Docker dependency, but hides dialect differences (JSONB, constraints, locking) and delays realistic migration testing.
2. **Full-copy variations**: Easy to read, but makes "what changed vs. baseline?" harder to audit and risks silent drift if fields are copied inconsistently.
3. **Full Event Sourcing**: Powerful audit log, but disproportionate complexity for an MVP.

## Trade-offs & Practical Consequences
- **Positive**: Running Postgres in Docker guarantees reproducible database behavior across machines. Storing explicit deltas makes deterministic diffing transparent and enforces baseline immutability at both the domain and database constraint levels.
- **Negative / Constraint**: Requires Docker running locally. Reading a resolved variation protocol requires applying `baseline_snapshot + variation_deltas` in the domain layer—which we will make a first-class, thoroughly unit-tested domain operation.
