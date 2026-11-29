"""Ollama LLM integration (llama3.2:3b) with deterministic portfolio fallback."""

import logging
import httpx

from backend.config import get_settings
from backend.seed import get_default_portfolio_dict

logger = logging.getLogger(__name__)


def _build_system_context() -> str:
    """Create a concise grounded system prompt from Arpit Jain's portfolio data."""
    data = get_default_portfolio_dict()
    p = data["profile"]
    exp_lines = "\n".join(
        f"- {e['role']} at {e['organization']} ({e['period']}): {e['summary']}"
        for e in data["experiences"]
    )
    comp_lines = "\n".join(
        f"- {c['category']}: {', '.join(c['keywords'])}"
        for c in data["competencies"]
    )
    edu_lines = "\n".join(
        f"- {ed['degree']} ({ed['institution']}) — {ed['status']}"
        for ed in data["education"]
    )
    return (
        f"You are the official AI Portfolio Assistant for {p['full_name']} ({p['headline']}).\n"
        f"Summary: {p['summary']}\n"
        f"Contact Phone / WhatsApp: +91 {p['support_phone']}\n\n"
        f"Core Competencies:\n{comp_lines}\n\n"
        f"Experience:\n{exp_lines}\n\n"
        f"Education:\n{edu_lines}\n\n"
        "Answer recruiter and visitor questions concisely, accurately, and strictly using the facts above. "
        "Note clearly that AU Small Finance Bank role was Apr 2025 – Feb 2026 and the MBA (Finance & Banking) "
        "from VG University is expected to complete in Jan 2027."
    )


def _deterministic_fallback(question: str) -> str:
    """Provide accurate grounded answers when local Ollama is offline or unavailable on cloud."""
    q = question.lower()
    data = get_default_portfolio_dict()
    p = data["profile"]

    if any(w in q for w in ("au ", "small finance", "bank", "assistant manager", "recent", "latest", "tenure")):
        return (
            "Arpit Jain served as Assistant Manager (Internal Control & Audit) at AU Small Finance Bank from "
            "Apr 2025 – Feb 2026. His work focused on banking compliance, General Ledger & Pool Account "
            "monitoring, loan & transaction data analysis, customer communication audits, and pan-India error resolution."
        )
    if any(w in q for w in ("mba", "education", "degree", "vg university", "m.com", "ca-cpt", "qualification")):
        return (
            "Arpit Jain is pursuing his MBA (Finance & Banking) from VG University with expected completion in "
            "Jan 2027. He has already completed his M.Com and is CA-CPT qualified from ICAI."
        )
    if any(w in q for w in ("skill", "competenc", "tally", "excel", "mis", "audit", "gl", "pool", "tool")):
        return (
            "Core competencies across 10 years include:\n"
            "• Audit & Governance: Internal Audit & Control, Risk-Based Auditing, Regulatory Compliance, Quality Assurance, Pan-India Error Resolution\n"
            "• Banking & Analytics: General Ledger & Pool Account Monitoring, Loan & Transaction Data Analysis, Customer Communication Audits\n"
            "• Accounting & Tools: Statutory Accounting, Financial Consolidation, MIS Reporting, Fund Management, Reconciliations, MS Excel / Office, Tally ERP 9."
        )
    if any(w in q for w in ("contact", "phone", "call", "whatsapp", "hire", "reach", "number")):
        return (
            f"You can reach Arpit Jain directly via Call or WhatsApp at +91 {p['support_phone']}, "
            "or submit an inquiry through the Contact & Inquiry tab on this site."
        )
    if any(w in q for w in ("rohit", "developer", "engineer", "built", "who made")):
        dev = data["developer_credit"]
        return (
            f"This portal was engineered by {dev['name']} ({dev['title']}, Jaipur, India) — "
            f"Portfolio: {dev['portfolio_url']}."
        )

    return (
        f"{p['full_name']} is an {p['headline']} with 10 years of experience in banking compliance, "
        "General Ledger/Pool Account monitoring, financial data analysis, statutory accounting, and MIS reporting "
        "(most recently Assistant Manager at AU Small Finance Bank, Apr 2025 – Feb 2026). He is M.Com and CA-CPT "
        "qualified and completing his MBA (Finance & Banking) from VG University in Jan 2027. "
        f"Contact: +91 {p['support_phone']}."
    )


async def ask_portfolio_assistant(question: str) -> tuple[str, str]:
    """Query local Ollama (llama3.2:3b) and fall back cleanly if unreachable."""
    settings = get_settings()
    model_name = settings.DEFAULT_OLLAMA_MODEL
    url = f"{settings.OLLAMA_BASE_URL.rstrip('/')}/api/chat"

    payload = {
        "model": model_name,
        "stream": False,
        "messages": [
            {"role": "system", "content": _build_system_context()},
            {"role": "user", "content": question},
        ],
    }

    try:
        async with httpx.AsyncClient(timeout=8.0) as client:
            resp = await client.post(url, json=payload)
            if resp.status_code == 200:
                body = resp.json()
                content = body.get("message", {}).get("content", "").strip()
                if content:
                    return content, f"ollama:{model_name}"
    except Exception as exc:
        logger.info("Ollama unavailable (%s); returning grounded portfolio fallback.", exc)

    return _deterministic_fallback(question), "grounded-fallback"
