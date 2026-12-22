# ADR-003: FastAPI and Pydantic v2 for API Contracts & Validation

- **Status**: Accepted
- **Date**: 2026-12-22

## Context
The platform requires a clean REST API with strict request/response validation, clear error reporting for invalid protocol deltas, and interactive documentation for local exploration and portfolio demos.

## Decision
Use **FastAPI** as the HTTP transport layer and **Pydantic v2** for API request/response schemas (DTOs) and input/output validation.

## Alternatives Considered
1. **Litestar**: Strong typing and built-in DTOs, but smaller ecosystem and less immediate recognition among reviewers.
2. **Flask / Django REST Framework**: Mature, but lacks native Pydantic v2 + automatic OpenAPI integration out of the box.

## Trade-offs & Practical Consequences
- **Positive**: Automatic Swagger/OpenAPI docs at `/docs`, fast Rust-backed validation via Pydantic v2, and seamless reuse of Pydantic's structured-output patterns when we reach the AI pipeline in Milestone 5.
- **Negative / Constraint**: Because FastAPI makes it tempting to pass Pydantic models straight into business logic and ORM queries, we enforce a strict boundary: `api/schemas/` belong to the HTTP layer and convert to/from `domain/` types at the use-case boundary.
