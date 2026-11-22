from __future__ import annotations
import time
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional
from services.common.db import db


@dataclass
class ModelSpec:
    id: str
    pool: str
    display_name: str
    cost_per_1k_input_usd: float
    cost_per_1k_output_usd: float
    monthly_budget_usd: float
    max_tokens: int = 4096
    temperature: float = 0.2


@dataclass
class ModelPool:
    name: str
    description: str
    models: List[str]
    failover_pool: Optional[str] = None


DEFAULT_MODELS: Dict[str, ModelSpec] = {
    "groq/llama-3.3-70b": ModelSpec(
        id="groq/llama-3.3-70b",
        pool="ultra-fast",
        display_name="Llama 3.3 70B (Groq Fast)",
        cost_per_1k_input_usd=0.00059,
        cost_per_1k_output_usd=0.00079,
        monthly_budget_usd=60.0
    ),
    "openai/gpt-4o-mini": ModelSpec(
        id="openai/gpt-4o-mini",
        pool="balanced",
        display_name="GPT-4o Mini (OpenAI)",
        cost_per_1k_input_usd=0.00015,
        cost_per_1k_output_usd=0.00060,
        monthly_budget_usd=120.0
    ),
    "anthropic/claude-3-5-sonnet": ModelSpec(
        id="anthropic/claude-3-5-sonnet",
        pool="high-reasoning",
        display_name="Claude 3.5 Sonnet (Deep Intel)",
        cost_per_1k_input_usd=0.00300,
        cost_per_1k_output_usd=0.01500,
        monthly_budget_usd=250.0
    ),
    "google/gemini-2.0-flash": ModelSpec(
        id="google/gemini-2.0-flash",
        pool="economy",
        display_name="Gemini 2.0 Flash (Google)",
        cost_per_1k_input_usd=0.00010,
        cost_per_1k_output_usd=0.00040,
        monthly_budget_usd=50.0
    ),
    "local/qwen2.5": ModelSpec(
        id="local/qwen2.5",
        pool="offline",
        display_name="Qwen 2.5 14B (Local Ollama)",
        cost_per_1k_input_usd=0.0,
        cost_per_1k_output_usd=0.0,
        monthly_budget_usd=0.0
    )
}

DEFAULT_POOLS: Dict[str, ModelPool] = {
    "ultra-fast": ModelPool("ultra-fast", "Sub-second initial firmographic sweeps", ["groq/llama-3.3-70b"], "balanced"),
    "balanced": ModelPool("balanced", "Production B2B web extraction & scoring", ["openai/gpt-4o-mini"], "economy"),
    "high-reasoning": ModelPool("high-reasoning", "Complex market synthesis and verifier audits", ["anthropic/claude-3-5-sonnet"], "balanced"),
    "economy": ModelPool("economy", "High-volume watchlist scans", ["google/gemini-2.0-flash"], "offline"),
    "offline": ModelPool("offline", "Zero-cloud local privacy mode", ["local/qwen2.5"], None)
}


class ModelSpendLedger:
    def __init__(self):
        self.spend_usd: Dict[str, float] = {m: 0.0 for m in DEFAULT_MODELS}
        self.call_count: Dict[str, int] = {m: 0 for m in DEFAULT_MODELS}

    def record_usage(self, model_id: str, tokens_in: int, tokens_out: int, cost_usd: float):
        if model_id in self.spend_usd:
            self.spend_usd[model_id] += cost_usd
            self.call_count[model_id] += 1

    def get_summary(self) -> Dict[str, Any]:
        return {
            "spend_usd": {k: round(v, 6) for k, v in self.spend_usd.items()},
            "call_count": self.call_count
        }


class FivePoolBudgetRouter:
    def __init__(self):
        self.registry = DEFAULT_MODELS.copy()
        self.pools = DEFAULT_POOLS.copy()
        self.ledger = ModelSpendLedger()

    def resolve_model(self, tenant_id: str, requested_pool: str = "balanced") -> ModelSpec:
        tenant = db.get_tenant(tenant_id)
        if tenant and tenant["current_spend_usd"] >= tenant["hard_cap_usd"]:
            return self.registry["local/qwen2.5"]

        pool_obj = self.pools.get(requested_pool, self.pools["balanced"])
        candidate_id = pool_obj.models[0]
        spec = self.registry.get(candidate_id, self.registry["openai/gpt-4o-mini"])

        if spec.monthly_budget_usd > 0 and self.ledger.spend_usd.get(spec.id, 0.0) >= spec.monthly_budget_usd:
            if pool_obj.failover_pool:
                return self.resolve_model(tenant_id, pool_obj.failover_pool)
            return self.registry["local/qwen2.5"]

        return spec

    def execute_call(self, tenant_id: str, pool: str, prompt: str) -> Dict[str, Any]:
        t0 = time.time()
        spec = self.resolve_model(tenant_id, pool)

        tokens_in = len(prompt.split()) * 2
        tokens_out = 150
        cost = (tokens_in / 1000.0) * spec.cost_per_1k_input_usd + (tokens_out / 1000.0) * spec.cost_per_1k_output_usd

        self.ledger.record_usage(spec.id, tokens_in, tokens_out, cost)
        db.update_tenant_spend(tenant_id, cost)
        duration_ms = round((time.time() - t0) * 1000.0 + 35.0, 2)

        return {
            "model_id": spec.id,
            "pool": spec.pool,
            "cost_usd": round(cost, 6),
            "tokens_used": tokens_in + tokens_out,
            "latency_ms": duration_ms
        }


global_router = FivePoolBudgetRouter()
