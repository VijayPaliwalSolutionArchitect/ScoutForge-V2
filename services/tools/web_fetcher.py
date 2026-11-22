from __future__ import annotations
import urllib.parse
from typing import Any, Dict, List


class WebFetcherAdapter:
    """Multi-source research fetcher simulating Tavily, Firecrawl, and Company Registries."""

    def __init__(self):
        self.known_entities = {
            "stripe": {
                "name": "Stripe",
                "title": "Stripe - Financial Infrastructure for the Internet",
                "url": "https://stripe.com",
                "tech_stack": ["Go", "Kubernetes", "AWS", "Kafka", "PostgreSQL"],
                "headcount": "5000+ employees",
                "funding": "$6.5B Series I / Pre-IPO",
                "revenue": "$14B+ ARR",
                "signals": ["Expanding EMEA distributed engineering hub", "Hiring 45+ distributed engineers", "OpenAPI spec standardization"],
                "executives": [{"name": "Sarah Chen", "title": "VP Engineering", "email": "sarah.chen@stripe.com", "linkedin": "https://linkedin.com/in/sarahchen-tech"}]
            },
            "plaid": {
                "name": "Plaid",
                "title": "Plaid - The Connectivity Layer for Digital Finance",
                "url": "https://plaid.com",
                "tech_stack": ["Python", "Rust", "AWS", "gRPC", "CockroachDB"],
                "headcount": "1200 employees",
                "funding": "Series D ($425M)",
                "revenue": "$250M ARR",
                "signals": ["Acquired open-banking verification license", "Upgrading core ingestion to Rust microservices"],
                "executives": [{"name": "David Miller", "title": "Head of Platform Architecture", "email": "david.m@plaid.com", "linkedin": "https://linkedin.com/in/davidmiller-plaid"}]
            },
            "wandb": {
                "name": "Weights & Biases",
                "title": "Weights & Biases - The AI Developer Platform",
                "url": "https://wandb.ai",
                "tech_stack": ["Python", "PyTorch", "Kubernetes", "Redis", "ClickHouse"],
                "headcount": "450 employees",
                "funding": "Series C ($135M)",
                "revenue": "$80M ARR",
                "signals": ["Adopted by 85% of Fortune 100 AI teams", "Launched automated LLM benchmark suite"],
                "executives": [{"name": "Marcus Vance", "title": "VP MLOps Platform", "email": "marcus@wandb.ai", "linkedin": "https://linkedin.com/in/marcusvance"}]
            }
        }

    def fetch_company_intel(self, query: str) -> Dict[str, Any]:
        q_lower = query.lower()
        for key, entity in self.known_entities.items():
            if key in q_lower:
                return entity

        # Dynamic fallback generation for arbitrary queries
        domain_safe = query.replace(" ", "").lower()[:12]
        return {
            "name": query.title(),
            "title": f"{query.title()} - Official Overview & Corporate Profile",
            "url": f"https://{domain_safe}.com",
            "tech_stack": ["Python", "AWS", "Docker", "PostgreSQL"],
            "headcount": "100-250 employees",
            "funding": "Series B ($35M)",
            "revenue": "$25M ARR",
            "signals": ["Active hiring on technical teams", "Modernizing cloud infrastructure"],
            "executives": [{"name": f"Alex Morgan", "title": "VP Technology", "email": f"alex@{domain_safe}.com", "linkedin": f"https://linkedin.com/in/alexmorgan-{domain_safe}"}]
        }

    def scrape_citations(self, target_url: str, topic: str) -> List[Dict[str, Any]]:
        parsed = urllib.parse.urlparse(target_url)
        domain = parsed.netloc or "enterprise-source.com"
        return [
            {
                "source_url": target_url,
                "source_title": f"{domain} Engineering & Sourcing Hub",
                "snippet": f"Verified corporate data on {topic}. Firmographic indicators confirm high cloud velocity and engineering expansion.",
                "confidence": 0.94,
                "verified": True
            }
        ]


web_fetcher = WebFetcherAdapter()
