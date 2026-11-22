from services.lead_scoring.engine import scoring_engine

def test_high_match_icp_score():
    res = scoring_engine.calculate_icp_score(
        candidate_tech_stack=["Kubernetes", "Go", "AWS", "Kafka", "Rust"],
        target_industry="FinTech Infrastructure",
        role="VP Engineering",
        funding_stage="Series C",
        headcount="500+ employees"
    )
    assert res["total_score"] >= 85.0
    assert res["priority_bucket"] == "fire"
    assert res["confidence"] >= 0.90

def test_low_match_icp_score():
    res = scoring_engine.calculate_icp_score(
        candidate_tech_stack=["PHP", "WordPress"],
        target_industry="FinTech Infrastructure",
        role="Junior Intern",
        funding_stage="Bootstrapped",
        headcount="5 employees"
    )
    assert res["total_score"] < 70.0
    assert res["priority_bucket"] == "cold"
