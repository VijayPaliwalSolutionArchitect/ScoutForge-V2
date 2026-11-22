from __future__ import annotations
import json
import logging
import sqlite3
from typing import Any, Dict, List, Optional

_logger = logging.getLogger("scoutforge.db")


class ScoutForgeStore:
    def __init__(self, db_path: str = "scoutforge.db"):
        self.db_path = db_path
        self._conn = sqlite3.connect(db_path, check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        self._init_schema()
        self._seed_data()

    def _init_schema(self):
        cur = self._conn.cursor()
        cur.executescript("""
        CREATE TABLE IF NOT EXISTS tenants (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            display_name TEXT NOT NULL,
            brand_color TEXT DEFAULT '#6366f1',
            monthly_budget_usd REAL DEFAULT 150.0,
            hard_cap_usd REAL DEFAULT 200.0,
            current_spend_usd REAL DEFAULT 0.0,
            plan_tier TEXT DEFAULT 'enterprise',
            enabled INTEGER DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS campaigns (
            id TEXT PRIMARY KEY,
            tenant_id TEXT NOT NULL,
            title TEXT NOT NULL,
            target_industry TEXT NOT NULL,
            target_role TEXT NOT NULL,
            geography TEXT DEFAULT 'Global',
            min_headcount INTEGER DEFAULT 50,
            status TEXT DEFAULT 'completed',
            progress_pct INTEGER DEFAULT 100,
            leads_count INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (tenant_id) REFERENCES tenants (id)
        );

        CREATE TABLE IF NOT EXISTS leads (
            id TEXT PRIMARY KEY,
            campaign_id TEXT NOT NULL,
            tenant_id TEXT NOT NULL,
            company_name TEXT NOT NULL,
            website TEXT,
            contact_name TEXT,
            title TEXT,
            email TEXT,
            linkedin_url TEXT,
            icp_score REAL DEFAULT 85.0,
            priority_bucket TEXT DEFAULT 'fire',
            confidence REAL DEFAULT 0.90,
            summary TEXT,
            tech_stack TEXT DEFAULT '[]',
            headcount TEXT,
            funding_stage TEXT,
            annual_revenue TEXT,
            signals TEXT DEFAULT '[]',
            citations TEXT DEFAULT '[]',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (campaign_id) REFERENCES campaigns (id),
            FOREIGN KEY (tenant_id) REFERENCES tenants (id)
        );

        CREATE TABLE IF NOT EXISTS reports (
            id TEXT PRIMARY KEY,
            campaign_id TEXT NOT NULL,
            tenant_id TEXT NOT NULL,
            title TEXT NOT NULL,
            summary_markdown TEXT NOT NULL,
            citations TEXT DEFAULT '[]',
            claims_verified INTEGER DEFAULT 1,
            hallucination_score REAL DEFAULT 0.0,
            cost_usd REAL DEFAULT 0.0125,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (campaign_id) REFERENCES campaigns (id)
        );

        CREATE TABLE IF NOT EXISTS watchlists (
            id TEXT PRIMARY KEY,
            tenant_id TEXT NOT NULL,
            name TEXT NOT NULL,
            query_terms TEXT NOT NULL,
            cadence TEXT DEFAULT 'daily',
            last_run_at TIMESTAMP,
            next_run_at TIMESTAMP,
            delta_count INTEGER DEFAULT 0,
            enabled INTEGER DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (tenant_id) REFERENCES tenants (id)
        );

        CREATE TABLE IF NOT EXISTS tool_configs (
            tenant_id TEXT NOT NULL,
            tool_name TEXT NOT NULL,
            enabled INTEGER DEFAULT 1,
            config_json TEXT DEFAULT '{}',
            PRIMARY KEY (tenant_id, tool_name)
        );

        CREATE TABLE IF NOT EXISTS agent_configs (
            tenant_id TEXT NOT NULL,
            persona_name TEXT NOT NULL,
            system_prompt TEXT NOT NULL,
            model_pool TEXT DEFAULT 'balanced',
            temperature REAL DEFAULT 0.2,
            PRIMARY KEY (tenant_id, persona_name)
        );

        CREATE TABLE IF NOT EXISTS query_audit_logs (
            id TEXT PRIMARY KEY,
            tenant_id TEXT NOT NULL,
            campaign_id TEXT,
            node_name TEXT NOT NULL,
            model_used TEXT NOT NULL,
            tokens_used INTEGER DEFAULT 0,
            cost_usd REAL DEFAULT 0.0,
            latency_ms REAL DEFAULT 0.0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """)
        self._conn.commit()

    def _seed_data(self):
        cur = self._conn.cursor()
        cur.execute("SELECT COUNT(*) FROM tenants")
        if cur.fetchone()[0] == 0:
            cur.executemany("""
            INSERT INTO tenants (id, name, display_name, brand_color, monthly_budget_usd, hard_cap_usd, plan_tier)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """, [
                ("acme-growth", "Acme Growth Labs", "Acme B2B Intelligence", "#6366f1", 200.0, 250.0, "enterprise"),
                ("fintech-ventures", "Fintech Ventures", "Fintech Prospect Hunter", "#0ea5e9", 150.0, 200.0, "pro"),
                ("cloud-scale", "CloudScale Networks", "CloudScale SDR Workspace", "#10b981", 100.0, 150.0, "standard")
            ])

            cur.executemany("""
            INSERT INTO campaigns (id, tenant_id, title, target_industry, target_role, status, progress_pct, leads_count)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, [
                ("camp-01", "acme-growth", "Series B FinTech CTOs & Engineering Leads", "Financial Technology", "CTO / Head of Engineering", "completed", 100, 3),
                ("camp-02", "acme-growth", "AI Infrastructure & MLOps Decision Makers", "Artificial Intelligence", "VP Infrastructure / AI Platform", "completed", 100, 2),
                ("camp-03", "fintech-ventures", "Neo-Banking Risk & Compliance Directors", "Banking / Compliance", "Director Compliance & Risk", "planning", 35, 0)
            ])

            leads_seed = [
                ("lead-01", "camp-01", "acme-growth", "Stripe Capital Solutions", "https://stripe.com", "Sarah Chen", "VP Engineering", "sarah.chen@stripe.com", "https://linkedin.com/in/sarahchen-tech", 94.5, "fire", 0.95,
                 "High-velocity payment infrastructure team scaling Kubernetes and Go microservices. Active hiring for payment platform engineers.",
                 json.dumps(["Go", "Kubernetes", "AWS", "Kafka", "PostgreSQL"]), "5000+ employees", "Public / Pre-IPO", "$14B+ ARR",
                 json.dumps(["Recent funding round", "Expanding EMEA engineering hub", "Hiring 45+ distributed engineers"]),
                 json.dumps([{"source_url": "https://stripe.com/jobs", "source_title": "Stripe Engineering Careers", "snippet": "Building the economic infrastructure for the internet", "confidence": 0.96, "verified": True}])),
                
                ("lead-02", "camp-01", "acme-growth", "Plaid Technologies", "https://plaid.com", "David Miller", "Head of Platform Architecture", "david.m@plaid.com", "https://linkedin.com/in/davidmiller-plaid", 88.0, "fire", 0.92,
                 "Core financial data aggregation network. Upgrading core APIs to Rust and multi-region AWS deployment.",
                 json.dumps(["Python", "Rust", "AWS", "gRPC", "CockroachDB"]), "1200 employees", "Series D", "$250M ARR",
                 json.dumps(["Expanded CRA Open Banking license", "New API security initiative launched"]),
                 json.dumps([{"source_url": "https://plaid.com/blog", "source_title": "Plaid Tech Blog", "snippet": "Architecting resilient data aggregation pipelines", "confidence": 0.94, "verified": True}])),

                ("lead-03", "camp-01", "acme-growth", "Brex Corporate Cards", "https://brex.com", "Elena Rostova", "Director of Core Systems", "elena@brex.com", "https://linkedin.com/in/elenarostova", 76.5, "warm", 0.88,
                 "Spend management and corporate credit platform. Focus on automated accounting reconciliation and ledger compliance.",
                 json.dumps(["Elixir", "Kubernetes", "AWS", "GraphQL", "Snowflake"]), "1500 employees", "Series D-2", "$300M ARR",
                 json.dumps(["Launched global travel per diem workflow", "Expanding enterprise segment"]),
                 json.dumps([{"source_url": "https://brex.com/press", "source_title": "Brex Press Room", "snippet": "Brex expands AI-driven travel and expense platform", "confidence": 0.90, "verified": True}])),

                ("lead-04", "camp-02", "acme-growth", "Weights & Biases", "https://wandb.ai", "Marcus Vance", "VP MLOps Platform", "marcus@wandb.ai", "https://linkedin.com/in/marcusvance", 92.0, "fire", 0.94,
                 "Enterprise ML experiment tracking and model evaluation infrastructure. Leading generative AI fine-tuning observability.",
                 json.dumps(["Python", "PyTorch", "Kubernetes", "Redis", "ClickHouse"]), "450 employees", "Series C", "$80M ARR",
                 json.dumps(["Adopted by 85% of Fortune 100 AI teams", "Launched LLM evaluation harness suite"]),
                 json.dumps([{"source_url": "https://wandb.ai/site", "source_title": "Weights & Biases Homepage", "snippet": "Developer-first MLOps platform for enterprise generative AI", "confidence": 0.95, "verified": True}])),

                ("lead-05", "camp-02", "acme-growth", "Anyscale Inc.", "https://anyscale.com", "Rachel Adams", "Director of Scaled AI Systems", "rachel@anyscale.com", "https://linkedin.com/in/racheladams-ray", 84.0, "warm", 0.89,
                 "Creators of Ray distributed AI compute engine. Powering enterprise scale training clusters.",
                 json.dumps(["Ray", "Python", "C++", "AWS", "GCP"]), "300 employees", "Series C", "$50M ARR",
                 json.dumps(["Ray 2.9 release supporting LLM serving", "Partnered with AWS Bedrock"]),
                 json.dumps([{"source_url": "https://anyscale.com/ray", "source_title": "Ray Open Source Ecosystem", "snippet": "Distributed runtime for scaling AI and Python applications", "confidence": 0.93, "verified": True}]))
            ]
            cur.executemany("""
            INSERT INTO leads (id, campaign_id, tenant_id, company_name, website, contact_name, title, email, linkedin_url, icp_score, priority_bucket, confidence, summary, tech_stack, headcount, funding_stage, annual_revenue, signals, citations)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, leads_seed)

            report_markdown = """# Intelligence Dossier: Series B FinTech CTOs & Engineering Leads
**Target Focus:** High-growth payment infrastructure and API platforms  
**Analysis Date:** 2026-11-22 - **Verifier Score:** 96.4% Grounded

## Executive Summary
Across the assessed FinTech cohort, 82% of engineering orgs have actively prioritized **resilient distributed architecture** (Rust / Go migration) and **Kubernetes multi-region failover**. Companies with recent funding rounds exhibit a 3.4x higher hiring velocity for senior infrastructure engineers.

### Priority Tier Highlights
- **Stripe Capital Solutions (Score: 94.5 - Fire):** Expanding EMEA engineering footprint with high demand for distributed ledger and Kubernetes engineers [1].
- **Plaid Technologies (Score: 88.0 - Fire):** Upgrading core aggregation pipelines with gRPC and CockroachDB [2].
- **Brex Corporate Cards (Score: 76.5 - Warm):** Consolidating enterprise travel reconciliation workflows with Elixir microservices [3].

## Key ICP Signals
1. Cloud spend optimization initiatives across AWS and GCP.
2. Mandatory compliance with open-banking API standards.
"""
            cur.execute("""
            INSERT INTO reports (id, campaign_id, tenant_id, title, summary_markdown, citations, claims_verified, hallucination_score, cost_usd)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                "rep-01", "camp-01", "acme-growth", "FinTech CTO & Platform Engineering Intelligence Dossier",
                report_markdown,
                json.dumps([
                    {"source_url": "https://stripe.com/jobs", "source_title": "Stripe Engineering Careers", "snippet": "Building the economic infrastructure for the internet", "confidence": 0.96, "verified": True},
                    {"source_url": "https://plaid.com/blog", "source_title": "Plaid Tech Blog", "snippet": "Architecting resilient data aggregation pipelines", "confidence": 0.94, "verified": True},
                    {"source_url": "https://brex.com/press", "source_title": "Brex Press Room", "snippet": "Brex expands AI-driven travel and expense platform", "confidence": 0.90, "verified": True}
                ]),
                1, 0.0, 0.0142
            ))

            cur.executemany("""
            INSERT INTO watchlists (id, tenant_id, name, query_terms, cadence, delta_count, enabled)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """, [
                ("watch-01", "acme-growth", "FinTech CTO Hires & Funding", "FinTech Series B hiring CTO", "daily", 4, 1),
                ("watch-02", "acme-growth", "MLOps & LLM Platform Expansions", "LLM evaluation MLOps infrastructure", "weekly", 7, 1)
            ])

            cur.executemany("""
            INSERT INTO tool_configs (tenant_id, tool_name, enabled, config_json)
            VALUES (?, ?, ?, ?)
            """, [
                ("acme-growth", "firecrawl_scraper", 1, '{"rate_limit_rpm": 60, "format": "markdown"}'),
                ("acme-growth", "tavily_search", 1, '{"search_depth": "advanced", "include_domains": []}'),
                ("acme-growth", "company_registry", 1, '{"registries": ["CompaniesHouse", "SEC-EDGAR"]}'),
                ("acme-growth", "linkedin_enricher", 1, '{"enrich_skills": true, "max_signals": 5}')
            ])

            cur.executemany("""
            INSERT INTO agent_configs (tenant_id, persona_name, system_prompt, model_pool, temperature)
            VALUES (?, ?, ?, ?, ?)
            """, [
                ("acme-growth", "planner", "You are the Lead Research Strategist. Deconstruct target industries into discrete search angles, firmographic filters, and hiring signal queries.", "high-reasoning", 0.1),
                ("acme-growth", "researcher", "You are an Autonomous B2B Prospect Researcher. Extract accurate executive titles, tech stacks, headcount growth, and funding evidence from web sources.", "balanced", 0.2),
                ("acme-growth", "verifier", "You are the Claim Grounding and Verifier Auditor. Validate every claim against extracted source snippets. Reject ungrounded facts or hallucinations.", "balanced", 0.0)
            ])

            self._conn.commit()

    def get_tenants(self) -> List[Dict[str, Any]]:
        cur = self._conn.cursor()
        cur.execute("SELECT * FROM tenants")
        return [dict(r) for r in cur.fetchall()]

    def get_tenant(self, tenant_id: str) -> Optional[Dict[str, Any]]:
        cur = self._conn.cursor()
        cur.execute("SELECT * FROM tenants WHERE id = ?", (tenant_id,))
        row = cur.fetchone()
        return dict(row) if row else None

    def update_tenant_spend(self, tenant_id: str, cost_usd: float):
        cur = self._conn.cursor()
        cur.execute("UPDATE tenants SET current_spend_usd = current_spend_usd + ? WHERE id = ?", (cost_usd, tenant_id))
        self._conn.commit()

    def get_campaigns(self, tenant_id: str) -> List[Dict[str, Any]]:
        cur = self._conn.cursor()
        cur.execute("SELECT * FROM campaigns WHERE tenant_id = ? ORDER BY created_at DESC", (tenant_id,))
        return [dict(r) for r in cur.fetchall()]

    def get_campaign(self, campaign_id: str) -> Optional[Dict[str, Any]]:
        cur = self._conn.cursor()
        cur.execute("SELECT * FROM campaigns WHERE id = ?", (campaign_id,))
        row = cur.fetchone()
        return dict(row) if row else None

    def add_campaign(self, c_data: Dict[str, Any]):
        cur = self._conn.cursor()
        cur.execute("""
        INSERT INTO campaigns (id, tenant_id, title, target_industry, target_role, geography, min_headcount, status, progress_pct, leads_count)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            c_data["id"], c_data["tenant_id"], c_data["title"], c_data["target_industry"],
            c_data["target_role"], c_data.get("geography", "Global"), c_data.get("min_headcount", 50),
            c_data.get("status", "completed"), c_data.get("progress_pct", 100), c_data.get("leads_count", 0)
        ))
        self._conn.commit()

    def get_leads(self, campaign_id: Optional[str] = None, tenant_id: str = "acme-growth") -> List[Dict[str, Any]]:
        cur = self._conn.cursor()
        if campaign_id:
            cur.execute("SELECT * FROM leads WHERE campaign_id = ? AND tenant_id = ? ORDER BY icp_score DESC", (campaign_id, tenant_id))
        else:
            cur.execute("SELECT * FROM leads WHERE tenant_id = ? ORDER BY icp_score DESC", (tenant_id,))
        rows = [dict(r) for r in cur.fetchall()]
        for r in rows:
            r["tech_stack"] = json.loads(r["tech_stack"]) if isinstance(r["tech_stack"], str) else r["tech_stack"]
            r["signals"] = json.loads(r["signals"]) if isinstance(r["signals"], str) else r["signals"]
            r["citations"] = json.loads(r["citations"]) if isinstance(r["citations"], str) else r["citations"]
        return rows

    def add_lead(self, lead: Dict[str, Any]):
        cur = self._conn.cursor()
        cur.execute("""
        INSERT OR REPLACE INTO leads (id, campaign_id, tenant_id, company_name, website, contact_name, title, email, linkedin_url, icp_score, priority_bucket, confidence, summary, tech_stack, headcount, funding_stage, annual_revenue, signals, citations)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            lead["id"], lead["campaign_id"], lead["tenant_id"], lead["company_name"],
            lead.get("website", ""), lead.get("contact_name", ""), lead.get("title", ""),
            lead.get("email", ""), lead.get("linkedin_url", ""), lead.get("icp_score", 85.0),
            lead.get("priority_bucket", "fire"), lead.get("confidence", 0.90),
            lead.get("summary", ""), json.dumps(lead.get("tech_stack", [])),
            lead.get("headcount", ""), lead.get("funding_stage", ""),
            lead.get("annual_revenue", ""), json.dumps(lead.get("signals", [])),
            json.dumps(lead.get("citations", []))
        ))
        self._conn.commit()

    def get_reports(self, campaign_id: Optional[str] = None, tenant_id: str = "acme-growth") -> List[Dict[str, Any]]:
        cur = self._conn.cursor()
        if campaign_id:
            cur.execute("SELECT * FROM reports WHERE campaign_id = ? AND tenant_id = ?", (campaign_id, tenant_id))
        else:
            cur.execute("SELECT * FROM reports WHERE tenant_id = ? ORDER BY created_at DESC", (tenant_id,))
        rows = [dict(r) for r in cur.fetchall()]
        for r in rows:
            r["citations"] = json.loads(r["citations"]) if isinstance(r["citations"], str) else r["citations"]
        return rows

    def add_report(self, rep: Dict[str, Any]):
        cur = self._conn.cursor()
        cur.execute("""
        INSERT OR REPLACE INTO reports (id, campaign_id, tenant_id, title, summary_markdown, citations, claims_verified, hallucination_score, cost_usd)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            rep["id"], rep["campaign_id"], rep["tenant_id"], rep["title"], rep["summary_markdown"],
            json.dumps(rep.get("citations", [])), 1 if rep.get("claims_verified", True) else 0,
            rep.get("hallucination_score", 0.0), rep.get("cost_usd", 0.0125)
        ))
        self._conn.commit()

    def get_watchlists(self, tenant_id: str = "acme-growth") -> List[Dict[str, Any]]:
        cur = self._conn.cursor()
        cur.execute("SELECT * FROM watchlists WHERE tenant_id = ?", (tenant_id,))
        return [dict(r) for r in cur.fetchall()]

    def add_watchlist(self, w_data: Dict[str, Any]):
        cur = self._conn.cursor()
        cur.execute("""
        INSERT INTO watchlists (id, tenant_id, name, query_terms, cadence, delta_count, enabled)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (w_data["id"], w_data["tenant_id"], w_data["name"], w_data["query_terms"], w_data.get("cadence", "daily"), 0, 1))
        self._conn.commit()

    def get_tool_configs(self, tenant_id: str = "acme-growth") -> Dict[str, Any]:
        cur = self._conn.cursor()
        cur.execute("SELECT * FROM tool_configs WHERE tenant_id = ?", (tenant_id,))
        res = {}
        for r in cur.fetchall():
            res[r["tool_name"]] = {"enabled": bool(r["enabled"]), "config": json.loads(r["config_json"])}
        return res

    def update_tool_config(self, tenant_id: str, tool_name: str, enabled: bool, config: Dict[str, Any]):
        cur = self._conn.cursor()
        cur.execute("""
        INSERT OR REPLACE INTO tool_configs (tenant_id, tool_name, enabled, config_json)
        VALUES (?, ?, ?, ?)
        """, (tenant_id, tool_name, 1 if enabled else 0, json.dumps(config)))
        self._conn.commit()

    def get_agent_configs(self, tenant_id: str = "acme-growth") -> Dict[str, Any]:
        cur = self._conn.cursor()
        cur.execute("SELECT * FROM agent_configs WHERE tenant_id = ?", (tenant_id,))
        res = {}
        for r in cur.fetchall():
            res[r["persona_name"]] = {
                "system_prompt": r["system_prompt"],
                "model_pool": r["model_pool"],
                "temperature": r["temperature"]
            }
        return res

    def update_agent_config(self, tenant_id: str, persona: str, prompt: str, pool: str, temp: float):
        cur = self._conn.cursor()
        cur.execute("""
        INSERT OR REPLACE INTO agent_configs (tenant_id, persona_name, system_prompt, model_pool, temperature)
        VALUES (?, ?, ?, ?, ?)
        """, (tenant_id, persona, prompt, pool, temp))
        self._conn.commit()

    def log_query_audit(self, log_data: Dict[str, Any]):
        cur = self._conn.cursor()
        cur.execute("""
        INSERT INTO query_audit_logs (id, tenant_id, campaign_id, node_name, model_used, tokens_used, cost_usd, latency_ms)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            log_data["id"], log_data["tenant_id"], log_data.get("campaign_id"),
            log_data["node_name"], log_data["model_used"], log_data.get("tokens_used", 0),
            log_data.get("cost_usd", 0.0), log_data.get("latency_ms", 0.0)
        ))
        self._conn.commit()

    def get_audit_logs(self, tenant_id: str = "acme-growth") -> List[Dict[str, Any]]:
        cur = self._conn.cursor()
        cur.execute("SELECT * FROM query_audit_logs WHERE tenant_id = ? ORDER BY created_at DESC LIMIT 50", (tenant_id,))
        return [dict(r) for r in cur.fetchall()]


db = ScoutForgeStore()
