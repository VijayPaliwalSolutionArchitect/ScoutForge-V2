# ScoutForge V2 — 5-Day Developer Onboarding Handbook

## Day 1: Architecture, Environment & Local Boot
- Clone repository and create local SQLite database.
- Run `python -m pytest tests/ -v` to verify green baseline.
- Start FastAPI backend (:8092) and Vite frontend (:5174).

## Day 2: Understanding the 4-Node Agentic Research Graph
- Trace `services/agent_graph/graph.py`.
- Understand the handoff between `Planner` -> `Researcher` -> `Verifier` -> `Reporter`.

## Day 3: Lead Scoring & Multi-Factor ICP Engine
- Review `services/lead_scoring/engine.py`.
- Explore weighting algorithms: Tech stack (35%), Role (25%), Firmographics (20%), Signals (20%).

## Day 4: 5-Pool Budget Router & Security Guardrails
- Inspect `services/ai_router/engine.py` and `guardrails/core.py`.
- Test PII redaction (PAN/Aadhaar/SSN) and prompt injection triggers.

## Day 5: Production Deployment & Evals Gate
- Execute `python -m evals.run_evals`.
- Build frontend with `npm run build`.
- Review Caddyfile and Docker deployment configs.
