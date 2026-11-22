from typing import Optional
from fastapi import APIRouter
from services.common.db import db

router = APIRouter()


@router.get("/")
def list_leads(campaign_id: Optional[str] = None, tenant_id: str = "acme-growth"):
    return db.get_leads(campaign_id=campaign_id, tenant_id=tenant_id)
