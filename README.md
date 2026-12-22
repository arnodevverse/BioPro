# AI Bio Lab (`ai-bio-lab`)

A Python-based **research decision-support backend** for food science and biotechnology laboratories, built step by step with clean system design, deterministic validation, and evidence-grounded AI hypothesis generation.

> **Decision-Support Disclaimer**: This platform is a research decision-support tool, not a validated scientific simulator. It must not invent probabilities, fabricate evidence, or recommend changes for live client samples without expert validation.

## Initial Scenario (v1)

- **Domain**: Yogurt fermentation (non-hazardous food-quality assay) focusing initially on **pH evolution over time** using synthetic historical data and curated literature.
- **Core Capabilities (Roadmap)**:
  1. Immutable, versioned baseline laboratory protocols.
  2. Non-mutating experimental variations stored as explicit deltas.
  3. Deterministic constraint validation and baseline-vs-variation diffing (pre-AI).
  4. Evidence-retrieved, citation-grounded multi-hypothesis generation (Milestone 5).
  5. Prediction-vs-measurement evaluation loop (Milestone 6).

## Architecture Overview

Built as a **modular monolith** following **lightweight Hexagonal Architecture (Ports & Adapters)**:
- `src/ai_bio_lab/domain/`: Pure Python domain models, invariants, and deterministic comparison rules (zero framework/DB/AI imports).
- `src/ai_bio_lab/application/`: Use-case orchestrators and abstract `Protocol` ports.
- `src/ai_bio_lab/infrastructure/`: PostgreSQL/SQLAlchemy 2.0 repositories, Alembic migrations, configuration, and AI/retrieval adapters.
- `src/ai_bio_lab/api/`: FastAPI transport layer and Pydantic v2 schemas.

See [`docs/adr/`](docs/adr/README.md) for Architecture Decision Records.

## Local Setup (Brick 1)

```powershell
# 1. Create and activate virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Install pip-tools and synced dependencies
pip install pip-tools
pip install -r requirements.txt -r requirements-dev.txt
pip install -e . --no-deps

# 3. Start PostgreSQL and run migrations
copy .env.example .env
docker compose up -d
alembic upgrade head

# 4. Run tests and start API
pytest -m "not integration"
uvicorn ai_bio_lab.api.main:app --reload
```
