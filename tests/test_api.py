"""API and PostgreSQL integration tests for Arpit Jain's portfolio backend."""

from fastapi.testclient import TestClient

from backend.main import app


def test_health_and_portfolio_endpoints() -> None:
    """Verify /api/health and /api/portfolio return confirmed Arpit Jain & developer data."""
    with TestClient(app) as client:
        health = client.get("/api/health")
        assert health.status_code == 200
        h_data = health.json()
        assert h_data["status"] == "ok"
        assert h_data["db_name"] == "arpitportfolio"
        assert h_data["postgres_connected"] is True
        assert h_data["support_phone"] == "8385942824"

        portfolio = client.get("/api/portfolio")
        assert portfolio.status_code == 200
        p_data = portfolio.json()
        assert p_data["storage_mode"] == "postgresql"
        assert p_data["profile"]["full_name"] == "Arpit Jain"
        assert p_data["profile"]["email"] == "infomailboxaj@gmail.com"
        assert any(
            exp["organization"] == "Kogta Financial (India) Limited"
            and exp["period"] == "March 2026 – Present"
            for exp in p_data["experiences"]
        )
        assert any(
            exp["organization"] == "AU Small Finance Bank Ltd."
            and exp["period"] == "April 2025 – February 2026"
            for exp in p_data["experiences"]
        )
        assert any(
            exp["organization"] == "Rishabh Constructions Pvt. Ltd."
            and exp["period"] == "July 2016 – February 2022"
            for exp in p_data["experiences"]
        )
        assert any(
            "MDS" in ed["institution"] and "2015" in ed["timeline"]
            for ed in p_data["education"]
        )
        assert len(p_data["blog_posts"]) == 10
        assert p_data["profile"]["resume_pdf_url"] == "/Resume_Arpit_Jain.pdf"
        assert p_data["developer_credit"]["name"] == "Rohit Jain"
        assert p_data["developer_credit"]["portfolio_url"] == "https://rohitjain-resume.vercel.app/"
        assert p_data["profile"]["google_maps_url"] == "https://maps.app.goo.gl/RGtGy8KY7uHhSBfF6"
        assert p_data["profile"]["linkedin_url"] == "https://www.linkedin.com/in/arpit-jain-868715ba/"


def test_subscriber_persistence() -> None:
    """Verify /api/subscribers persists subscribers to PostgreSQL and local system."""
    with TestClient(app) as client:
        resp = client.post(
            "/api/subscribers",
            json={
                "name": "Audit Subscriber",
                "email": "audit.subscriber@example.com",
                "phone": "9876543210",
                "topic": "Banking Compliance Updates",
            },
        )
        assert resp.status_code == 201
        data = resp.json()
        assert data["persisted_to"] == "postgresql"
        assert data["saved_to_disk"] is True
        assert data["total"] >= 1

        listing = client.get("/api/subscribers")
        assert listing.status_code == 200
        assert listing.json()["total"] >= 1


def test_chat_endpoint_fallback_or_ollama() -> None:
    """Verify /api/chat answers via LLM or asks visitor to connect on mobile."""
    with TestClient(app) as client:
        resp = client.post(
            "/api/chat",
            json={"question": "When did Arpit finish at AU Small Finance Bank?"},
        )
        assert resp.status_code == 200
        body = resp.json()
        assert "answer" in body
        assert "llm_available" in body
        if not body["llm_available"]:
            assert "83859" in body["answer"]
            assert "Arpit Jain" in body["answer"]


def test_inquiry_persistence() -> None:
    """Verify /api/inquiries persists an inquiry to PostgreSQL."""
    with TestClient(app) as client:
        resp = client.post(
            "/api/inquiries",
            json={
                "name": "Test Recruiter",
                "organization": "Audit Corp",
                "phone": "9999999999",
                "email": "recruiter@example.com",
                "country": "India",
                "category": "Job Opportunities",
                "subject": "Internal Control Manager Opportunity",
                "service_topic": "Internal control positions",
                "message": "Interested in discussing an Internal Control opportunity.",
                "consent": True,
                "website": "",
            },
        )
        assert resp.status_code == 201
        created = resp.json()
        assert created["persisted_to"] == "postgresql"
        assert created["name"] == "Test Recruiter"


def test_huggingface_router_chat_path(monkeypatch) -> None:
    """Verify Hugging Face Router integration activates when HF_TOKEN is configured."""
    import asyncio
    from backend.config import get_settings
    from backend import ollama_service

    monkeypatch.setenv("HF_TOKEN", "hf_test_token_123")
    get_settings.cache_clear()

    class _MockResponse:
        status_code = 200

        def json(self):
            return {
                "choices": [
                    {"message": {"content": "Arpit Jain works at Kogta Financial (India) Limited."}}
                ]
            }

    class _MockAsyncClient:
        def __init__(self, *args, **kwargs):
            pass

        async def __aenter__(self):
            return self

        async def __aexit__(self, *args):
            return False

        async def post(self, url, headers=None, json=None):
            assert url == "https://router.huggingface.co/v1/chat/completions"
            assert headers["Authorization"] == "Bearer hf_test_token_123"
            assert json["model"] == "meta-llama/Llama-3.2-3B-Instruct"
            return _MockResponse()

    monkeypatch.setattr(ollama_service.httpx, "AsyncClient", _MockAsyncClient)
    try:
        assert "20-12-1992" in ollama_service._build_system_context()
        assert ollama_service.active_llm_provider().startswith("huggingface:")
        answer, ok = asyncio.run(ollama_service.ask_portfolio_assistant("Where does Arpit work?"))
        assert ok is True
        assert "Kogta Financial" in answer
    finally:
        monkeypatch.delenv("HF_TOKEN", raising=False)
        get_settings.cache_clear()
