from services.agent_graph.graph import agentic_graph
from services.common.db import db

def test_agentic_research_loop_execution():
    res = agentic_graph.run_campaign(
        tenant_id="acme-growth",
        campaign_title="E2E Agentic Test Campaign",
        target_industry="Artificial Intelligence",
        target_role="Head of AI"
    )
    assert res["status"] == "completed"
    assert res["leads_discovered"] >= 3
    assert res["claims_verified"] is True
    assert "campaign_id" in res

def test_citation_provenance_integrity():
    reports = db.get_reports(tenant_id="acme-growth")
    assert len(reports) >= 1
    citations = reports[0]["citations"]
    assert len(citations) >= 1
    assert "source_url" in citations[0]
    assert citations[0]["confidence"] >= 0.85
