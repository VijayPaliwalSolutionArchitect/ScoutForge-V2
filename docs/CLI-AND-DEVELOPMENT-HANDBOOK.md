# ScoutForge V2 — CLI & Development Handbook

## 1. Quickstart Commands

```bash
# 1. Run Backend Core
cd "C:\Vijay-Projects\ScoutForge - V2"
python -m uvicorn services.api.app.main:app --host 0.0.0.0 --port 8092 --reload

# 2. Run React Frontend
cd "C:\Vijay-Projects\ScoutForge - V2\frontend"
npm run dev

# 3. Execute Pytest Test Suite
cd "C:\Vijay-Projects\ScoutForge - V2"
python -m pytest tests/ -v

# 4. Run Automated Evals Release Gate
python -m evals.run_evals
```

---

## 2. Environment Variables (.env)

```ini
ENV=development
DEBUG=true
API_PORT=8092
GATEWAY_PORT=8086
DATABASE_URL=sqlite:///scoutforge.db
JWT_SECRET=scoutforge_dev_jwt_secret_32_bytes_min
SIMULATE=true
DEFAULT_TENANT_ID=acme-growth
FIRECRAWL_API_KEY=mock_firecrawl_key
TAVILY_API_KEY=mock_tavily_key
```
