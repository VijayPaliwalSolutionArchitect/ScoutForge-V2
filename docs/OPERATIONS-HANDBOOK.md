# ScoutForge V2 — Operations Handbook

## 1. Health & Probes
- **Liveness Probe:** `GET /healthz` → Returns HTTP 200 with service health status.
- **Readiness Probe:** `GET /readyz` → Validates SQLite database connection and agent graph initialization.

## 2. Daily Backups & Database Retention
- The database is persisted at `scoutforge.db`.
- Daily automated snapshots: `cp scoutforge.db backups/scoutforge_$(date +%Y%m%d).db`.
- Query audit logs rotate every 90 days.

## 3. Scaling & Rate Limiting
- Concurrent research campaigns: 10 per tenant by default.
- Rate limits on web fetching: 60 requests/minute per tenant.
