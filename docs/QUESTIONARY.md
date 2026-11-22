# ScoutForge V2 — 20-Question Architectural Questionnaire & Deep-Dive

## Q1: How does ScoutForge V2 differ from V1?
V1 was a talent-acquisition candidate filtering script. V2 is an autonomous **B2B Agentic Research & Lead Intelligence Platform** that deploys multi-agent loops across live company web sources, calculates decomposable ICP scores, and compiles audit dossiers with verifiable citation links.

## Q2: How does the 4-node research graph operate?
1. Planner analyzes target industry/role and devises search angles.
2. Researcher fans out across web tools (Firecrawl, Tavily, Company Registries).
3. Verifier checks facts, detects hallucinations, and confirms source URLs.
4. Reporter structures the final intelligence dossier.

## Q3: What is the ICP scoring methodology?
A multi-factor 0–100 score:
- 35% Tech stack alignment (Kubernetes, Go, Rust, AWS, PyTorch, etc.)
- 25% Role & executive seniority fit
- 20% Headcount and funding stage fit
- 20% Market momentum and hiring velocity

## Q4: How is data isolated across enterprise tenants?
Every lead, campaign, report, and trace is tagged with a `tenant_id` and filtered at the database query layer. Pytest tests verify 0 cross-tenant data bleed.

## Q5: How does the 5-pool model budget router protect margins?
Each model has a monthly budget cap. When a tenant hits their hard cap ($250 for Acme Growth), the router seamlessly downgrades calls to local models (`local/qwen2.5`) at $0.00 cost.
