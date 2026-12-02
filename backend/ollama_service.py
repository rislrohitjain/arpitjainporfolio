"""Multi-provider LLM chat support (Gemini / Groq / OpenAI / Ollama) with mobile fallback."""

import logging
import os
import httpx

from backend.config import get_settings
from backend.seed import get_default_portfolio_dict

logger = logging.getLogger(__name__)


def _resolved_hf_token() -> str:
    """Return configured Hugging Face access token from standard env var names."""
    settings = get_settings()
    return (
        settings.HF_TOKEN.strip()
        or settings.HUGGINGFACE_API_KEY.strip()
        or os.getenv("HUGGINGFACEHUB_API_TOKEN", "").strip()
    )


def active_llm_provider() -> str:
    """Return the active configured LLM provider name without exposing secrets."""
    settings = get_settings()
    if _resolved_hf_token():
        return f"huggingface:{settings.HF_LLM_MODEL}"
    if settings.GEMINI_API_KEY.strip():
        return f"gemini:{settings.GEMINI_MODEL}"
    if settings.GROQ_API_KEY.strip():
        return f"groq:{settings.GROQ_MODEL}"
    if settings.OPENROUTER_API_KEY.strip():
        return f"openrouter:{settings.OPENROUTER_MODEL}"
    if settings.OPENAI_API_KEY.strip():
        return f"openai:{settings.OPENAI_MODEL}"
    if os.getenv("VERCEL") and any(
        host in settings.OLLAMA_BASE_URL for host in ("localhost", "127.0.0.1", "host.docker.internal")
    ):
        return "unconfigured-on-vercel"
    return f"ollama:{settings.DEFAULT_OLLAMA_MODEL}"


def _build_system_context() -> str:
    """Create a concise grounded system prompt from Arpit Jain's updated portfolio & LinkedIn data."""
    data = get_default_portfolio_dict()
    p = data["profile"]
    exp_lines = "\n".join(
        f"- {e['role']} at {e['organization']} ({e['period']}, {e['location']}): {e['summary']} Key points: {'; '.join(e['achievements'])}"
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
        f"Official Home Address: {p['address']}\n"
        f"Work Location: {p['work_location']}\n"
        "Date of Birth (DOB — share only when explicitly asked): 20-12-1992 (20 December 1992)\n"
        f"Summary: {p['biography']}\n"
        f"Email: {p['email']} | Mobile / WhatsApp: +91 {p['support_phone']}\n"
        f"LinkedIn: {p['linkedin_url']}\n"
        f"Spoken Languages: English (Full Professional), Hindi (Full Professional)\n\n"
        f"Skills & Expertise:\n{comp_lines}\n\n"
        f"Work Experience:\n{exp_lines}\n\n"
        f"Education:\n{edu_lines}\n\n"
        "IMPORTANT RULES:\n"
        "1. Always reply in English unless the visitor asks in Hindi.\n"
        "2. Answer concisely (2-4 sentences) using ONLY the verified facts above — never invent or substitute placeholder addresses, dates, or companies.\n"
        "3. Do not reveal internal technical architecture details of this website. If asked something beyond this "
        f"profile or for direct scheduling, invite them to connect with Arpit Jain at {p['email']} or +91 {p['support_phone']}."
    )


def _mobile_connect_fallback() -> str:
    """Ask the visitor to connect directly with Arpit Jain on mobile when no LLM is reachable."""
    settings = get_settings()
    raw = settings.SUPPORT_PHONE
    formatted = f"+91 {raw[:5]} {raw[5:]}" if len(raw) == 10 else f"+91 {raw}"
    return (
        "Live AI chat support is currently unavailable. "
        f"Please connect directly with Arpit Jain on mobile at {formatted} (Call or WhatsApp) "
        "or submit your inquiry using the Contact form."
    )


async def _try_gemini(question: str, system_prompt: str) -> str | None:
    """Query Google Gemini API when GEMINI_API_KEY is configured."""
    settings = get_settings()
    api_key = settings.GEMINI_API_KEY.strip()
    if not api_key:
        return None
    models_to_try = []
    for m in (settings.GEMINI_MODEL, "gemini-2.5-flash", "gemini-2.0-flash", "gemini-flash-latest"):
        if m and m not in models_to_try:
            models_to_try.append(m)
    payload = {
        "system_instruction": {"parts": [{"text": system_prompt}]},
        "contents": [{"role": "user", "parts": [{"text": question}]}],
        "generationConfig": {"temperature": 0.3, "maxOutputTokens": 350},
    }
    try:
        async with httpx.AsyncClient(timeout=15.0) as client:
            for model in models_to_try:
                url = (
                    f"https://generativelanguage.googleapis.com/v1beta/models/"
                    f"{model}:generateContent?key={api_key}"
                )
                resp = await client.post(url, json=payload)
                if resp.status_code == 200:
                    data = resp.json()
                    candidates = data.get("candidates", [])
                    if candidates:
                        parts = candidates[0].get("content", {}).get("parts", [])
                        text = "".join(p.get("text", "") for p in parts).strip()
                        if text:
                            return text
    except Exception as exc:
        logger.warning("Gemini API call failed: %s", exc)
    return None


async def _try_openai_compatible(
    url: str, api_key: str, model: str, question: str, system_prompt: str
) -> str | None:
    """Query Groq or OpenAI chat completions endpoint when key is configured."""
    if not api_key:
        return None
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    payload = {
        "model": model,
        "temperature": 0.3,
        "max_tokens": 350,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question},
        ],
    }
    try:
        async with httpx.AsyncClient(timeout=15.0) as client:
            resp = await client.post(url, headers=headers, json=payload)
            if resp.status_code == 200:
                choices = resp.json().get("choices", [])
                if choices:
                    content = choices[0].get("message", {}).get("content", "").strip()
                    if content:
                        return content
    except Exception as exc:
        logger.warning("Cloud LLM call (%s) failed: %s", url, exc)
    return None


def _pick_best_ollama_model(models: list[str], preferred: str) -> str:
    """Choose the best English-capable chat model available in Ollama, skipping embedding models."""
    chat_models = [m for m in models if "embed" not in m.lower()]
    pool = chat_models or models
    priority = [
        preferred,
        "llama3.2:latest",
        "llama3.1:latest",
        "llama3.1:8b",
        "gemma3:latest",
        "gemma3:4b",
        "phi3:latest",
        "llama3.2:1b",
        "mistral:latest",
    ]
    for candidate in priority:
        if candidate and candidate in pool:
            return candidate
    return pool[0]


async def _try_ollama(question: str, system_prompt: str) -> str | None:
    """Query configured Ollama URLs and auto-discover an available local model."""
    settings = get_settings()
    running_on_vercel = bool(os.getenv("VERCEL"))
    candidates = [
        settings.OLLAMA_BASE_URL.rstrip("/"),
        "http://host.docker.internal:11435",
        "http://localhost:11435",
        "http://host.docker.internal:11434",
        "http://localhost:11434",
    ]
    seen: list[str] = []
    for c in candidates:
        if not c or c in seen:
            continue
        if running_on_vercel and any(h in c for h in ("localhost", "127.0.0.1", "host.docker.internal")):
            continue
        seen.append(c)
    if not seen:
        return None

    async with httpx.AsyncClient(timeout=90.0) as client:
        for base_url in seen:
            try:
                tags_resp = await client.get(f"{base_url}/api/tags", timeout=3.0)
                if tags_resp.status_code != 200:
                    continue
                models = [m.get("name", "") for m in tags_resp.json().get("models", []) if m.get("name")]
                if not models:
                    continue
                chosen_model = _pick_best_ollama_model(models, settings.DEFAULT_OLLAMA_MODEL)
                chat_resp = await client.post(
                    f"{base_url}/api/chat",
                    json={
                        "model": chosen_model,
                        "stream": False,
                        "keep_alive": "15m",
                        "options": {"num_predict": 220, "temperature": 0.1},
                        "messages": [
                            {"role": "system", "content": system_prompt},
                            {"role": "user", "content": question},
                        ],
                    },
                    timeout=90.0,
                )
                if chat_resp.status_code == 200:
                    content = chat_resp.json().get("message", {}).get("content", "").strip()
                    if content:
                        return content
            except Exception:
                continue
    return None


async def _try_huggingface(question: str, system_prompt: str) -> str | None:
    """Query Hugging Face Inference Router chat completions when HF_TOKEN is configured."""
    settings = get_settings()
    token = _resolved_hf_token()
    if not token:
        return None
    models_to_try: list[str] = []
    for candidate in (
        settings.HF_LLM_MODEL,
        "meta-llama/Llama-3.2-3B-Instruct",
        "meta-llama/Llama-3.1-8B-Instruct",
        "Qwen/Qwen2.5-7B-Instruct",
    ):
        if candidate and candidate not in models_to_try:
            models_to_try.append(candidate)

    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    try:
        async with httpx.AsyncClient(timeout=20.0) as client:
            for model in models_to_try:
                payload = {
                    "model": model,
                    "temperature": 0.3,
                    "max_tokens": 350,
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": question},
                    ],
                }
                resp = await client.post(
                    "https://router.huggingface.co/v1/chat/completions",
                    headers=headers,
                    json=payload,
                )
                if resp.status_code == 200:
                    choices = resp.json().get("choices", [])
                    if choices:
                        content = choices[0].get("message", {}).get("content", "").strip()
                        if content:
                            return content
                else:
                    logger.warning("Hugging Face (%s) returned HTTP %s", model, resp.status_code)
    except Exception as exc:
        logger.warning("Hugging Face Inference Router call failed: %s", exc)
    return None


async def ask_portfolio_assistant(question: str) -> tuple[str, bool]:
    """Query Cloud LLM (Hugging Face/Gemini/Groq/OpenRouter/OpenAI) or Ollama; fallback to mobile connect."""
    settings = get_settings()
    system_prompt = _build_system_context()

    # 1. Hugging Face Serverless Inference Router (works locally & live Vercel when HF_TOKEN is set)
    if _resolved_hf_token():
        ans = await _try_huggingface(question, system_prompt)
        if ans:
            return ans, True

    # 2. Google Gemini (works locally & live Vercel when GEMINI_API_KEY is set)
    if settings.GEMINI_API_KEY.strip():
        ans = await _try_gemini(question, system_prompt)
        if ans:
            return ans, True

    # 2. Groq (works locally & live Vercel when GROQ_API_KEY is set)
    if settings.GROQ_API_KEY.strip():
        ans = await _try_openai_compatible(
            "https://api.groq.com/openai/v1/chat/completions",
            settings.GROQ_API_KEY.strip(),
            settings.GROQ_MODEL,
            question,
            system_prompt,
        )
        if ans:
            return ans, True

    # 3. OpenRouter (when OPENROUTER_API_KEY is set)
    if settings.OPENROUTER_API_KEY.strip():
        ans = await _try_openai_compatible(
            "https://openrouter.ai/api/v1/chat/completions",
            settings.OPENROUTER_API_KEY.strip(),
            settings.OPENROUTER_MODEL,
            question,
            system_prompt,
        )
        if ans:
            return ans, True

    # 4. OpenAI (when OPENAI_API_KEY is set)
    if settings.OPENAI_API_KEY.strip():
        ans = await _try_openai_compatible(
            "https://api.openai.com/v1/chat/completions",
            settings.OPENAI_API_KEY.strip(),
            settings.OPENAI_MODEL,
            question,
            system_prompt,
        )
        if ans:
            return ans, True

    # 5. Local / Docker / Public Ollama (auto-detects port 11435/11434 and installed model)
    ans = await _try_ollama(question, system_prompt)
    if ans:
        return ans, True

    return _mobile_connect_fallback(), False
