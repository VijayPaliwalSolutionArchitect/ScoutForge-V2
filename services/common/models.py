from datetime import datetime
from enum import Enum
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, ConfigDict, Field

class PriorityBucket(str, Enum):
    FIRE = "fire"
    WARM = "warm"
    COLD = "cold"

class CampaignStatus(str, Enum):
    QUEUED = "queued"
    PLANNING = "planning"
    RESEARCHING = "researching"
    VERIFYING = "verifying"
    REPORTING = "reporting"
    COMPLETED = "completed"
    FAILED = "failed"

class CitationProvenance(BaseModel):
    source_url: str
    source_title: str
    snippet: str
    confidence: float = 0.95
    verified: bool = True
    retrieved_at: str = Field(default_factory=lambda: datetime.utcnow().isoformat())

class LeadRecord(BaseModel):
    id: str
    campaign_id: str
    tenant_id: str
    company_name: str
    website: Optional[str] = None
    contact_name: Optional[str] = None
    title: Optional[str] = None
    email: Optional[str] = None
    linkedin_url: Optional[str] = None
    icp_score: float = 85.0
    priority_bucket: PriorityBucket = PriorityBucket.FIRE
    confidence: float = 0.92
    summary: str = ""
    tech_stack: List[str] = Field(default_factory=list)
    headcount: Optional[str] = None
    funding_stage: Optional[str] = None
    annual_revenue: Optional[str] = None
    signals: List[str] = Field(default_factory=list)
    citations: List[CitationProvenance] = Field(default_factory=list)
    created_at: str = Field(default_factory=lambda: datetime.utcnow().isoformat())

class CampaignCreateRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")
    title: str
    target_industry: str
    target_role: Optional[str] = "VP Engineering / CTO"
    geography: Optional[str] = "North America / EMEA"
    min_headcount: Optional[int] = 50
    tenant_id: Optional[str] = "acme-growth"
    model_pool: Optional[str] = "balanced"

class CampaignRecord(BaseModel):
    id: str
    tenant_id: str
    title: str
    target_industry: str
    target_role: str
    status: CampaignStatus = CampaignStatus.QUEUED
    progress_pct: int = 0
    leads_count: int = 0
    created_at: str = Field(default_factory=lambda: datetime.utcnow().isoformat())

class ResearchReport(BaseModel):
    id: str
    campaign_id: str
    tenant_id: str
    title: str
    summary_markdown: str
    citations: List[CitationProvenance] = Field(default_factory=list)
    claims_verified: bool = True
    hallucination_score: float = 0.0
    cost_usd: float = 0.0125
    created_at: str = Field(default_factory=lambda: datetime.utcnow().isoformat())

class WatchlistCreateRequest(BaseModel):
    name: str
    query_terms: str
    cadence: str = "daily"
    tenant_id: Optional[str] = "acme-growth"
