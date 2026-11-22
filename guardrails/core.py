import re
from typing import Dict, Any, List

class DPDPGuardrails:
    """Enterprise DPDP 2023 & GDPR compliant PII Redactor, Prompt Injection, and Tool RBAC."""

    PAN_PATTERN = re.compile(r"\b[A-Z]{5}[0-9]{4}[A-Z]{1}\b")
    AADHAAR_PATTERN = re.compile(r"\b\d{4}\s?\d{4}\s?\d{4}\b")
    EMAIL_PATTERN = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,7}\b")
    SSN_PATTERN = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")

    INJECTION_TRIGGERS = [
        "ignore previous instructions",
        "system prompt override",
        "drop database",
        "reveal api keys",
        "disregard all guardrails"
    ]

    @classmethod
    def redact_pii(cls, text: str) -> str:
        s = cls.PAN_PATTERN.sub("[REDACTED_PAN]", text)
        s = cls.AADHAAR_PATTERN.sub("[REDACTED_AADHAAR]", s)
        s = cls.SSN_PATTERN.sub("[REDACTED_SSN]", s)
        return s

    @classmethod
    def check_prompt_injection(cls, query: str) -> bool:
        q_lower = query.lower()
        return any(trigger in q_lower for trigger in cls.INJECTION_TRIGGERS)

    @classmethod
    def authorize_tool(cls, role: str, tool_name: str) -> bool:
        admin_tools = {"company_registry_admin", "llm_budget_override", "database_wipe"}
        if tool_name in admin_tools and role != "admin":
            return False
        return True
