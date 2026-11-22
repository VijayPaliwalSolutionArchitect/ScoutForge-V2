import csv
import io
import json
from fastapi import APIRouter, Response
from services.common.db import db

router = APIRouter()


@router.get("/leads/csv")
def export_leads_csv(tenant_id: str = "acme-growth"):
    leads = db.get_leads(tenant_id=tenant_id)
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["ID", "Company", "Contact", "Title", "Email", "LinkedIn", "ICP Score", "Priority", "Tech Stack", "Headcount", "Funding"])

    for l in leads:
        writer.writerow([
            l["id"], l["company_name"], l.get("contact_name", ""), l.get("title", ""),
            l.get("email", ""), l.get("linkedin_url", ""), l["icp_score"],
            l["priority_bucket"].upper(), ", ".join(l.get("tech_stack", [])),
            l.get("headcount", ""), l.get("funding_stage", "")
        ])

    return Response(
        content=output.getvalue(),
        media_type="text/csv",
        headers={"Content-Disposition": f"attachment; filename=scoutforge_leads_{tenant_id}.csv"}
    )


@router.get("/leads/json")
def export_leads_json(tenant_id: str = "acme-growth"):
    leads = db.get_leads(tenant_id=tenant_id)
    return leads
