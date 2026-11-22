# ScoutForge V2 — Capabilities & Enterprise Features

## 1. Overview
ScoutForge V2 is an **Enterprise Agentic Research & B2B Lead Intelligence Platform**. It transitions the project from a localized candidate-filtering script into an autonomous, multi-tenant market intelligence pipeline.

---

## 2. Core Capabilities Matrix

| Capability | Module / Layer | Technical Implementation | SLA / Performance Target |
| :--- | :--- | :--- | :--- |
| **Agentic Research Graph** | `services/agent_graph/graph.py` | 4-Node LangGraph cycle (`Planner` -> `Researcher` -> `Verifier` -> `Reporter`) | $\le 45\text{s}$ per 5-lead market sweep |
| **Multi-Factor ICP Scoring** | `services/lead_scoring/engine.py` | 4-Factor decomposable score (Tech stack, Role, Firmographics, Signals) | Deterministic 0–100 score with factor breakdown |
| **Priority Classification** | `services/lead_scoring/engine.py` | 🔥 **Fire** ($\ge 85$), ☀️ **Warm** ($70-84$), ❄️ **Cold** ($<70$) | Instant categorization |
| **Citation Integrity** | `services/tools/web_fetcher.py` | Verifiable URL, snippet extraction, and claim audit | $100\%$ claims backed by verifiable sources |
| **5-Pool Budget Router** | `services/ai_router/engine.py` | Dynamic model router with monthly spend caps and fallback | $\le 5\text{ms}$ model resolution latency |
| **Production Guardrails** | `guardrails/core.py` | DPDP 2023 / GDPR PII redactor + prompt injection defense | Zero PAN/Aadhaar/SSN leaks |
| **Hard Evals Gate** | `evals/run_evals.py` | Automated release blocker (Precision, Faithfulness, Refusal) | $\ge 85\%$ Precision, $\ge 90\%$ Faithfulness |
| **Continuous Watchlists** | `services/api/app/routers/watchlists.py` | Cron-driven delta re-research | Daily / Weekly automated checks |

---

## 3. Autonomous 4-Node Agentic Loop
1. **Planner Node:** Ingests target industry, job role, and geography; deconstructs them into search strategies and firmographic filters.
2. **Researcher Node:** Fans out across corporate registries, SEC-EDGAR, and live web sources (simulating Firecrawl/Tavily).
3. **Verifier Node:** Cross-audits extracted claims against source snippets, flags ungrounded assertions, and scores confidence.
4. **Reporter Node:** Synthesizes an executive intelligence dossier with verified citation anchors and exportable CRM fields.
