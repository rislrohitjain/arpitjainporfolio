"""LLM chat support integration with direct mobile connect fallback."""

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
        f"You are the official Chat Support Assistant for {p['full_name']} ({p['headline']}).\n"
        f"Summary: {p['summary']}\n"
        f"Mobile / WhatsApp: +91 {p['support_phone']}\n"
        f"Email: {p['email']}\n"
        f"LinkedIn: {p['linkedin_url']}\n\n"
        f"Core Competencies:\n{comp_lines}\n\n"
        f"Experience:\n{exp_lines}\n\n"
        f"Education:\n{edu_lines}\n\n"
        "Answer visitor questions politely, concisely, and strictly using the facts above. "
        "Do not reveal internal technical architecture details. If a user asks something outside this profile, "
        f"invite them to connect directly with Arpit Jain on mobile at +91 {p['support_phone']}."
    )


def _mobile_connect_fallback() -> str:
    """Ask the visitor to connect directly with Arpit Jain on mobile when LLM is unavailable."""
    settings = get_settings()
    raw = settings.SUPPORT_PHONE
    formatted = f"+91 {raw[:5]} {raw[5:]}" if len(raw) == 10 else f"+91 {raw}"
    return (
        "Live AI chat support is currently unavailable. "
        f"Please connect directly with Arpit Jain on mobile at {formatted} (Call or WhatsApp) "
        "or submit your inquiry using the Contact form."
    )


async def ask_portfolio_assistant(question: str) -> tuple[str, bool]:
    """Query configured LLM; if unavailable, ask visitor to connect on mobile."""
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
                    return content, True
    except Exception as exc:
        logger.info("LLM chat endpoint unreachable (%s); returning mobile connect prompt.", exc)

    return _mobile_connect_fallback(), False
