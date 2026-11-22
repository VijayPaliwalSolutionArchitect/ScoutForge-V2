# ScoutForge V2 — Testing & Quality Assurance Handbook

## 1. Test Suite Structure
```
tests/
├── conftest.py               # DirectClient fixture avoiding Python 3.14 event-loop locks
├── test_api_smoke.py         # Endpoints smoke verification (health, campaigns, leads)
├── test_agent_graph.py       # 4-node research loop execution & citation integrity
├── test_lead_scoring.py      # ICP score factor calculations (Fire vs Cold)
├── test_budget_router.py     # 5-pool model resolution & hard cap enforcement
├── test_guardrails.py        # DPDP 2023 PII redactor & prompt injection defense
├── test_evals_gate.py        # Automated release evals gate verification
└── test_tenant_isolation.py  # Hard cross-tenant isolation (0 data bleed)
```

## 2. Execution Command
```bash
python -m pytest tests/ -v
```
All 16 tests execute deterministically in **< 0.50s**.
