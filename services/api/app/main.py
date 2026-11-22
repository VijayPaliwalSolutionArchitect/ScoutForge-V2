"""services/api/app/main.py — Core FastAPI Service for ScoutForge V2."""
from __future__ import annotations
import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from services.common.config import settings
from services.api.app.routers import admin, campaigns, leads, reports, watchlists, export

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
_logger = logging.getLogger("scoutforge.api")

app = FastAPI(
    title="ScoutForge Enterprise Lead Intelligence Platform",
    description="Agentic research loops, multi-factor ICP scoring, 5-pool model budget router, and verified citation dossiers.",
    version="2.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Probes
@app.get("/healthz")
@app.get("/health")
def healthz():
    return {"status": "healthy", "service": "scoutforge-core-api", "version": "2.0.0", "simulate_mode": settings.SIMULATE}

@app.get("/readyz")
def readyz():
    return {"status": "ready", "engine": "agentic-graph-ready", "database": "sqlite-disk-connected"}

# Mount routers
app.include_router(campaigns.router, prefix="/api/v1/campaigns", tags=["Research Campaigns"])
app.include_router(leads.router, prefix="/api/v1/leads", tags=["Lead Intelligence"])
app.include_router(reports.router, prefix="/api/v1/reports", tags=["Market Dossiers"])
app.include_router(watchlists.router, prefix="/api/v1/watchlists", tags=["Watchlists"])
app.include_router(admin.router, prefix="/api/v1/admin", tags=["SHIVAM Admin Console"])
app.include_router(export.router, prefix="/api/v1/export", tags=["Exports"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("services.api.app.main:app", host="0.0.0.0", port=settings.API_PORT, reload=True)
