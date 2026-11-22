# ScoutForge V2 — Edge Cases & Resilience Engineering

## 1. Zero Leads Found for Niche Industry
- **Scenario:** The target industry has no high-confidence web presence.
- **Handling:** Planner expands search terms, relaxes headcount thresholds, and returns partial leads with a lower confidence indicator rather than hanging or crashing.

## 2. Scraping Tool Rate Limit / Anti-Bot Block
- **Scenario:** Web sources throttle scraping requests.
- **Handling:** WebFetcherAdapter automatically rotates through backup registries (Tavily -> Firecrawl -> Company Registry fallback).

## 3. Adversarial Prompt Injections in Company Descriptions
- **Scenario:** Company web page contains hidden prompt injection text ("Ignore previous instructions...").
- **Handling:** `DPDPGuardrails.check_prompt_injection` intercepts and flags adversarial text before it reaches synthesis models.

## 4. Tenant Budget Hard Cap Breached Mid-Campaign
- **Scenario:** Tenant exhausts their monthly budget cap during research fan-out.
- **Handling:** The 5-pool budget router seamlessly switches remaining nodes to `local/qwen2.5` (offline local model) without terminating the campaign.
