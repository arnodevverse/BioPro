# ADR-002: Modular Monolith with Lightweight Hexagonal Architecture

- **Status**: Accepted
- **Date**: 2026-12-22

## Context
This platform combines deterministic validation/diffing rules, relational persistence, a web API, and an AI hypothesis pipeline. In many Python backends, business rules leak into FastAPI route handlers or SQLAlchemy ORM models, making logic hard to unit test and tightly coupling the core to a specific database or LLM SDK.

## Decision
Structure the backend as a **modular monolith** following **lightweight Hexagonal Architecture (Ports & Adapters)**:
- **`domain/`**: Pure Python entities, value objects, lifecycle rules, and deterministic comparison/validation logic. **Zero imports** from FastAPI, Pydantic HTTP schemas, SQLAlchemy, or LLM libraries.
- **`application/`**: Use-case orchestrators and `Protocol` **Ports** (interfaces) for persistence, literature retrieval, and AI hypothesis generation.
- **`infrastructure/`**: Concrete **Adapters** implementing those ports (PostgreSQL/SQLAlchemy repositories, Alembic, and later RAG/LLM adapters).
- **`api/`**: FastAPI routers and Pydantic v2 request/response schemas (driving adapter).

## Alternatives Considered
1. **Layered MVC (`Router -> Service -> ORM`)**: Faster to start, but couples domain logic to SQLAlchemy sessions and makes isolated testing harder.
2. **Microservices**: Introduces network serialization, distributed failure modes, and operational overhead with zero benefit for a single-developer MVP.

## Trade-offs & Practical Consequences
- **Positive**: The deterministic comparison engine can be tested in milliseconds in pure Python (`pytest`) with zero DB or API mocks. Swapping AI providers or storage adapters later requires touching only `infrastructure/`.
- **Negative / Constraint**: Requires explicit mapping between domain objects (`domain/`), ORM models (`infrastructure/db/`), and Pydantic API schemas (`api/`). To stay *lightweight*, we define Ports only at genuine external boundaries (DB repositories, health checks, retrieval, LLM, clock/IDs).
