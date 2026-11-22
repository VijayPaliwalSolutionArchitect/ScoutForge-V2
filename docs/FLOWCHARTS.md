# ScoutForge V2 — Flowcharts & Sequence Workflows

## 1. Autonomous Research Execution Flow
```mermaid
sequenceDiagram
    autonumber
    actor User as SDR / Growth Lead
    participant API as FastAPI Gateway
    participant Graph as Agentic Research Graph
    participant Tools as Web Fetcher (Firecrawl/Tavily)
    participant Scorer as ICP Lead Scorer
    participant DB as SQLite Disk Store

    User->>API: POST /api/v1/campaigns/ {title, industry, role}
    API->>Graph: run_campaign(tenant_id, params)
    Graph->>Graph: Node 1: Planner (High-Reasoning Pool)
    Graph->>Tools: Node 2: Researcher (Fan-Out Web Fetch)
    Tools-->>Graph: Return Company Firmographics & Execs
    Graph->>Scorer: calculate_icp_score(tech, role, funding)
    Scorer-->>Graph: Return Score (85+) & Priority (Fire)
    Graph->>Graph: Node 3: Verifier (Grounding Audit)
    Graph->>DB: Node 4: Reporter (Save Dossier & Leads)
    DB-->>API: Return Campaign & Report Record
    API-->>User: HTTP 200 {status: "completed", leads: 3}
```
