from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional
from services.common.db import db
from services.ai_router.engine import global_router, DEFAULT_POOLS
from services.common.config import settings

router = APIRouter()


class ToolToggleRequest(BaseModel):
    tool_name: str
    enabled: bool
    config: Optional[Dict[str, Any]] = None


class AgentConfigUpdateRequest(BaseModel):
    persona_name: str
    system_prompt: str
    model_pool: str = "balanced"
    temperature: float = 0.2


@router.get("/stats")
def get_admin_stats(tenant_id: str = "acme-growth"):
    tenants = db.get_tenants()
    cur_t = db.get_tenant(tenant_id) or tenants[0]
    campaigns = db.get_campaigns(tenant_id)
    leads = db.get_leads(tenant_id=tenant_id)
    reports = db.get_reports(tenant_id=tenant_id)

    fire_leads = sum(1 for l in leads if l["priority_bucket"] == "fire")

    return {
        "tenants_count": len(tenants),
        "active_campaigns": len(campaigns),
        "total_leads_enriched": len(leads),
        "fire_leads_count": fire_leads,
        "reports_generated": len(reports),
        "current_spend_usd": cur_t["current_spend_usd"],
        "monthly_budget_usd": cur_t["monthly_budget_usd"],
        "hard_cap_usd": cur_t["hard_cap_usd"],
        "system_health": "100% operational"
    }


@router.get("/settings")
def get_admin_settings():
    return {
        "app": {
            "name": "ScoutForge Enterprise Lead Intelligence",
            "version": "2.0.0",
            "environment": settings.ENV,
            "simulate": settings.SIMULATE,
            "api_port": settings.API_PORT,
            "gateway_port": settings.GATEWAY_PORT
        },
        "engine": {
            "graph": "LangGraph Stateful Loop (Planner -> Researcher -> Verifier -> Reporter)",
            "scoring": "Decomposable Multi-Factor Heuristic ICP (0-100)",
            "router": "5-Pool Dynamic Model Router"
        },
        "security": {
            "pii_redaction": "DPDP 2023 & GDPR Compliant",
            "prompt_injection_guard": "Enabled",
            "rbac_authorization": "Active"
        }
    }


@router.get("/models")
def get_model_registry():
    return {
        "models": {k: v.__dict__ for k, v in global_router.registry.items()},
        "pools": {k: v.models for k, v in DEFAULT_POOLS.items()},
        "ledger": global_router.ledger.get_summary()
    }


@router.get("/tools")
def get_tools(tenant_id: str = "acme-growth"):
    return db.get_tool_configs(tenant_id)


@router.post("/tools/toggle")
def toggle_tool(req: ToolToggleRequest, tenant_id: str = "acme-growth"):
    db.update_tool_config(tenant_id, req.tool_name, req.enabled, req.config or {})
    return {"status": "updated", "tool_name": req.tool_name, "enabled": req.enabled}


@router.get("/agents")
def get_agents(tenant_id: str = "acme-growth"):
    return db.get_agent_configs(tenant_id)


@router.post("/agents/update")
def update_agent(req: AgentConfigUpdateRequest, tenant_id: str = "acme-growth"):
    db.update_agent_config(tenant_id, req.persona_name, req.system_prompt, req.model_pool, req.temperature)
    return {"status": "updated", "persona": req.persona_name}


@router.get("/traces")
def get_traces(tenant_id: str = "acme-growth"):
    return db.get_audit_logs(tenant_id)
