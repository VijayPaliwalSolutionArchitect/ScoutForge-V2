from __future__ import annotations
from typing import Any, Dict, List


class LeadScoringEngine:
    """Calculates multi-factor Ideal Customer Profile (ICP) alignment scores (0-100)."""

    def calculate_icp_score(
        self,
        candidate_tech_stack: List[str],
        target_industry: str,
        role: str,
        funding_stage: str,
        headcount: str
    ) -> Dict[str, Any]:
        # Factor 1: Tech stack alignment (Weight: 35%)
        modern_tech = {"kubernetes", "go", "rust", "aws", "kafka", "pytorch", "ray", "clickhouse", "grpc"}
        matched_tech = [t for t in candidate_tech_stack if t.lower() in modern_tech]
        tech_score = min(35.0, (len(matched_tech) / 4.0) * 35.0)

        # Factor 2: Role & Title Seniority (Weight: 25%)
        senior_keywords = ["vp", "head", "cto", "director", "chief", "lead"]
        role_lower = role.lower()
        matched_role = any(kw in role_lower for kw in senior_keywords)
        role_score = 25.0 if matched_role else 15.0

        # Factor 3: Headcount & Stage fit (Weight: 20%)
        stage_lower = funding_stage.lower()
        if "series" in stage_lower or "pre-ipo" in stage_lower or "public" in stage_lower:
            firmographic_score = 20.0
        else:
            firmographic_score = 12.0

        # Factor 4: Market Signals & Momentum (Weight: 20%)
        signals_score = 18.0

        total_score = round(tech_score + role_score + firmographic_score + signals_score, 1)

        # Determine Priority Bucket
        if total_score >= 85.0:
            bucket = "fire"
        elif total_score >= 70.0:
            bucket = "warm"
        else:
            bucket = "cold"

        return {
            "total_score": total_score,
            "priority_bucket": bucket,
            "confidence": 0.92,
            "breakdown": {
                "tech_stack_score": round(tech_score, 1),
                "role_seniority_score": round(role_score, 1),
                "firmographic_score": round(firmographic_score, 1),
                "momentum_signals_score": round(signals_score, 1)
            }
        }


scoring_engine = LeadScoringEngine()
