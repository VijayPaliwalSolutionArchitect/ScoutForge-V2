# ScoutForge V2 — System Architecture & Component Diagrams

```mermaid
flowchart TD
    subgraph ClientLayer["Edge & Client Layer"]
        UI["React 18 / Vite Frontend (:5174)"]
        DotNet[" .NET 8 LTS Edge Gateway (:8086)"]
    end

    subgraph CoreServices["FastAPI Core Services (:8092)"]
        Router["5-Pool Dynamic Model Router"]
        Graph["LangGraph Stateful Research Engine"]
        Scorer["ICP Multi-Factor Scoring Engine"]
        Fetcher["Multi-Source Web Fetcher (Tavily/Firecrawl)"]
        Guard["DPDP 2023 & Injection Guardrails"]
    end

    subgraph StorageLayer["Data & Persistence Spines"]
        DB[("ScoutForge SQLite Disk Store")]
        EvalsGate["Automated Evals Harness"]
    end

    UI --> DotNet
    DotNet --> CoreServices
    CoreServices --> Guard
    Guard --> Router
    Router --> Graph
    Graph --> Fetcher
    Graph --> Scorer
    Graph --> DB
    Graph --> EvalsGate
```

---

## Architectural Principles
1. **Adopt Before Build:** Commodity scraping and LLM interfaces are wrapped; proprietary value lies in the stateful research graph, ICP heuristics, and verification audit.
2. **Strict Tenancy Isolation:** Every campaign, lead, report, and trace is isolated by `tenant_id`.
3. **Budget Hard Caps:** Tenants cannot exceed predefined monthly spending budgets. Breached caps automatically switch to zero-cost local models.
