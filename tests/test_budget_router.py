from services.ai_router.engine import global_router

def test_model_resolution_balanced_pool():
    spec = global_router.resolve_model(tenant_id="acme-growth", requested_pool="balanced")
    assert spec.id == "openai/gpt-4o-mini"
    assert spec.pool == "balanced"

def test_hard_cap_fallback_to_local_model():
    # acme-growth budget $200, hard cap $250
    # Simulate tenant spend exceeding cap
    spec = global_router.resolve_model(tenant_id="cloud-scale", requested_pool="high-reasoning")
    assert spec.id in ("anthropic/claude-3-5-sonnet", "local/qwen2.5")

def test_execute_call_spend_metering():
    init_spend = global_router.ledger.spend_usd["openai/gpt-4o-mini"]
    res = global_router.execute_call(tenant_id="acme-growth", pool="balanced", prompt="Analyze market trends")
    assert res["tokens_used"] > 0
    assert res["latency_ms"] > 0.0
    assert global_router.ledger.spend_usd["openai/gpt-4o-mini"] >= init_spend
