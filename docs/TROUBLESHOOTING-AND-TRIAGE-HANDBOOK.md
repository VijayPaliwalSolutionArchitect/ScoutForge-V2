# ScoutForge V2 — Troubleshooting & Triage Handbook

## Symptom 1: Research Campaign Stuck at "Planning"
- **Cause:** Model provider latency or rate limit hit on `high-reasoning` pool.
- **Remedy:** The 5-pool router automatically falls back to `balanced` pool. If manual override is needed, toggle the model in `/admin/agents`.

## Symptom 2: Black Screen or Rendering Failure in Frontend
- **Protection:** All admin routes are protected by `AdminErrorBoundary`.
- **Remedy:** Click the `🔄 Reload View` button in the UI or check DevTools console for API connection issues.

## Symptom 3: Evals Gate Failure
- **Checks:**
  1. Ensure research precision is $\ge 85\%$.
  2. Confirm negative refusal detects prompt injection triggers.
  3. Verify cross-tenant leak count is strictly 0.
