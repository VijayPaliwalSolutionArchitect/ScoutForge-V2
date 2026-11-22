from fastapi import APIRouter, HTTPException
from services.common.db import db
from services.common.models import CampaignCreateRequest
from services.agent_graph.graph import agentic_graph

router = APIRouter()


@router.get("/")
def list_campaigns(tenant_id: str = "acme-growth"):
    return db.get_campaigns(tenant_id)


@router.get("/{campaign_id}")
def get_campaign(campaign_id: str):
    c = db.get_campaign(campaign_id)
    if not c:
        raise HTTPException(status_code=404, detail="Campaign not found")
    return c


@router.post("/")
def create_campaign(req: CampaignCreateRequest):
    res = agentic_graph.run_campaign(
        tenant_id=req.tenant_id or "acme-growth",
        campaign_title=req.title,
        target_industry=req.target_industry,
        target_role=req.target_role or "VP Engineering",
        geography=req.geography or "Global",
        min_headcount=req.min_headcount or 50,
        model_pool=req.model_pool or "balanced"
    )
    return res
