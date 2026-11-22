# ScoutForge V2 — Production Runbooks

## Runbook 1: Production Launch & Process Management
```bash
# Start Core Backend
python -m uvicorn services.api.app.main:app --host 0.0.0.0 --port 8092

# Start Frontend Server
npm --prefix frontend run preview -- --port 5174
```

## Runbook 2: Automated Model Failover Drill
- In the event of an OpenAI or Anthropic API outage, the 5-pool router automatically cascades requests:
  `high-reasoning` -> `balanced` -> `economy` -> `offline (local)`.

## Runbook 3: Tenant Budget Quota Adjustments
- Update tenant budget:
  ```python
  from services.common.db import db
  cur = db._conn.cursor()
  cur.execute("UPDATE tenants SET monthly_budget_usd = ?, hard_cap_usd = ? WHERE id = ?", (300.0, 350.0, "acme-growth"))
  db._conn.commit()
  ```
