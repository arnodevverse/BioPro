# ADR-001: Initial Scenario — Yogurt Fermentation & pH Evolution Over Time

- **Status**: Accepted
- **Date**: 2026-12-22

## Context
Food-science and biotechnology protocols span diverse assays with complex chemical and biological interactions. Building a generic platform without a concrete anchor scenario leads to over-abstracted schemas and untestable AI outputs. At the same time, the initial scenario must be non-hazardous, accessible to technical reviewers, and rich enough to demonstrate step ordering, equipment limits, parameter bounds, and time-series measurements.

## Decision
Start exclusively with **yogurt fermentation**, focusing initially on **pH and its evolution over time** (`pH(t)` checkpoints across incubation) using **synthetic historical data and curated scientific literature**. Clearly distinguish synthetic data from verified scientific evidence at both the data-model and API layers. Defer titratable acidity and additional food-quality assays to future iterations.

Initial five-step baseline protocol:
1. Milk standardization & heat treatment (85 °C, 30 min)
2. Cooling to inoculation temperature (42 °C)
3. Starter culture inoculation (*L. bulgaricus* + *S. thermophilus*, 2.0% w/w)
4. Controlled incubation (42 °C, 5.0 h; pH time-series checkpoints)
5. Rapid cooling & stop (cool to 4 °C at target pH <= 4.5)

## Alternatives Considered
1. **Olive oil peroxide value & polyphenol spectrophotometry**: Strong analytical chemistry flavor, but involves organic solvents and single-point endpoint measurements rather than a time-series curve.
2. **Multi-scenario generic protocol engine from day one**: Encourages premature abstraction before real domain invariants are tested.

## Trade-offs & Practical Consequences
- **Positive**: pH over time is intuitive for technical reviewers, naturally models time-series target profiles, and offers clear cause-and-effect relationships (e.g., incubation temperature or starter ratio shifting acidification rate) without hazardous lab procedures.
- **Negative / Constraint**: We must avoid hardcoding "yogurt" into the core engine's structural abstractions—parameters, equipment bounds, and measurement series must be data-driven so new food-quality scenarios can plug in later without rewriting the engine.
