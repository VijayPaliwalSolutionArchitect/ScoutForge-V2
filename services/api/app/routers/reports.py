from typing import Optional
from fastapi import APIRouter, HTTPException
from services.common.db import db

router = APIRouter()


@router.get("/")
def list_reports(campaign_id: Optional[str] = None, tenant_id: str = "acme-growth"):
    return db.get_reports(campaign_id=campaign_id, tenant_id=tenant_id)


@router.get("/{report_id}")
def get_report(report_id: str, tenant_id: str = "acme-growth"):
    reports = db.get_reports(tenant_id=tenant_id)
    for r in reports:
        if r["id"] == report_id:
            return r
    raise HTTPException(status_code=404, detail="Report not found")
