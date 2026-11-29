"""FastAPI application entrypoint for Arpit Jain's Portfolio."""

from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from sqlalchemy import text
from sqlalchemy.orm import Session

from backend.config import get_settings
from backend.database import get_db, init_database, is_db_available
from backend.models import (
    AuditEngagement,
    ChatLog,
    ContactInquiry,
    CoreCompetency,
    EducationCredential,
    ExperienceItem,
    FAQItem,
    PortfolioProfile,
)
from backend.ollama_service import ask_portfolio_assistant
from backend.seed import get_default_portfolio_dict, seed_database

_in_memory_inquiries: list[dict[str, Any]] = []


class InquiryCreate(BaseModel):
    """Validated contact/audit inquiry payload."""

    name: str = Field(..., min_length=2, max_length=140)
    organization: str = Field(default="", max_length=160)
    phone: str = Field(default="", max_length=40)
    email: str = Field(default="", max_length=140)
    service_topic: str = Field(..., min_length=2, max_length=120)
    message: str = Field(..., min_length=4, max_length=2000)


class ChatRequest(BaseModel):
    """Validated AI assistant chat prompt."""

    question: str = Field(..., min_length=2, max_length=800)


@asynccontextmanager
async def lifespan(_app: FastAPI):
    """Initialize PostgreSQL tables and seed data on startup."""
    connected = init_database()
    if connected:
        for db in get_db():
            if db is not None:
                seed_database(db)
    yield


settings = get_settings()
app = FastAPI(
    title="Arpit Jain — Internal Control & Audit Portfolio API",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def _serialize_portfolio(db: Session | None) -> dict[str, Any]:
    """Read full portfolio payload from PostgreSQL or fall back to seeded dict."""
    fallback = get_default_portfolio_dict()
    if db is None:
        return {**fallback, "storage_mode": "in-memory-fallback"}

    profile = db.get(PortfolioProfile, 1)
    if profile is None:
        seed_database(db)
        profile = db.get(PortfolioProfile, 1)

    if profile is None:
        return {**fallback, "storage_mode": "in-memory-fallback"}

    competencies = (
        db.query(CoreCompetency).order_by(CoreCompetency.sort_order.asc()).all()
    )
    experiences = (
        db.query(ExperienceItem).order_by(ExperienceItem.sort_order.asc()).all()
    )
    projects = (
        db.query(AuditEngagement).order_by(AuditEngagement.sort_order.asc()).all()
    )
    education = (
        db.query(EducationCredential).order_by(EducationCredential.sort_order.asc()).all()
    )
    faqs = db.query(FAQItem).order_by(FAQItem.sort_order.asc()).all()

    return {
        "storage_mode": "postgresql",
        "db_name": settings.DB_NAME,
        "profile": {
            "id": profile.id,
            "full_name": profile.full_name,
            "headline": profile.headline,
            "tagline": profile.tagline,
            "summary": profile.summary,
            "experience_years": profile.experience_years,
            "location": profile.location,
            "support_phone": profile.support_phone,
            "email": profile.email,
            "highlights": profile.highlights,
            "stats": profile.stats,
        },
        "competencies": [
            {
                "id": c.id,
                "category": c.category,
                "title": c.title,
                "description": c.description,
                "proficiency": c.proficiency,
                "keywords": c.keywords,
                "icon": c.icon,
            }
            for c in competencies
        ],
        "experiences": [
            {
                "id": e.id,
                "role": e.role,
                "organization": e.organization,
                "period": e.period,
                "location": e.location,
                "employment_type": e.employment_type,
                "summary": e.summary,
                "achievements": e.achievements,
                "tags": e.tags,
            }
            for e in experiences
        ],
        "projects": [
            {
                "id": pr.id,
                "code": pr.code,
                "title": pr.title,
                "domain": pr.domain,
                "impact_metric": pr.impact_metric,
                "summary": pr.summary,
                "deliverables": pr.deliverables,
                "tools": pr.tools,
            }
            for pr in projects
        ],
        "education": [
            {
                "id": ed.id,
                "degree": ed.degree,
                "institution": ed.institution,
                "specialization": ed.specialization,
                "status": ed.status,
                "timeline": ed.timeline,
                "details": ed.details,
            }
            for ed in education
        ],
        "faqs": [
            {
                "id": f.id,
                "topic": f.topic,
                "question": f.question,
                "answer": f.answer,
            }
            for f in faqs
        ],
        "developer_credit": fallback["developer_credit"],
    }


@app.get("/api/health")
def health_check(db: Session | None = Depends(get_db)) -> dict[str, Any]:
    """Report backend, PostgreSQL, and Ollama configuration status."""
    db_ok = False
    if db is not None and is_db_available():
        try:
            db.execute(text("SELECT 1"))
            db_ok = True
        except Exception:
            db_ok = False

    return {
        "status": "ok",
        "db_type": settings.DB_TYPE,
        "db_name": settings.DB_NAME,
        "postgres_connected": db_ok,
        "ollama_model": settings.DEFAULT_OLLAMA_MODEL,
        "support_phone": settings.SUPPORT_PHONE,
    }


@app.get("/api/portfolio")
def get_portfolio(db: Session | None = Depends(get_db)) -> dict[str, Any]:
    """Return full portfolio payload for the Angular SPA."""
    return _serialize_portfolio(db)


@app.get("/api/inquiries")
def list_inquiries(db: Session | None = Depends(get_db)) -> list[dict[str, Any]]:
    """Return recent contact inquiries (count/summary) from PostgreSQL or memory."""
    if db is None:
        return _in_memory_inquiries[-20:]
    rows = (
        db.query(ContactInquiry)
        .order_by(ContactInquiry.created_at.desc())
        .limit(20)
        .all()
    )
    return [
        {
            "id": r.id,
            "name": r.name,
            "organization": r.organization,
            "service_topic": r.service_topic,
            "created_at": r.created_at.isoformat() if r.created_at else None,
        }
        for r in rows
    ]


@app.post("/api/inquiries", status_code=201)
def create_inquiry(
    payload: InquiryCreate,
    db: Session | None = Depends(get_db),
) -> dict[str, Any]:
    """Persist a new visitor inquiry to PostgreSQL (or memory fallback)."""
    if db is None:
        entry = {
            "id": len(_in_memory_inquiries) + 1,
            "name": payload.name.strip(),
            "organization": payload.organization.strip(),
            "phone": payload.phone.strip(),
            "email": payload.email.strip(),
            "service_topic": payload.service_topic.strip(),
            "message": payload.message.strip(),
            "persisted_to": "in-memory-fallback",
        }
        _in_memory_inquiries.append(entry)
        return entry

    record = ContactInquiry(
        name=payload.name.strip(),
        organization=payload.organization.strip(),
        phone=payload.phone.strip(),
        email=payload.email.strip(),
        service_topic=payload.service_topic.strip(),
        message=payload.message.strip(),
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return {
        "id": record.id,
        "name": record.name,
        "organization": record.organization,
        "service_topic": record.service_topic,
        "created_at": record.created_at.isoformat() if record.created_at else None,
        "persisted_to": "postgresql",
    }


@app.post("/api/chat")
async def chat_with_assistant(
    payload: ChatRequest,
    db: Session | None = Depends(get_db),
) -> dict[str, str]:
    """Answer visitor questions via Ollama (llama3.2:3b) with grounded fallback."""
    question = payload.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Question cannot be empty.")

    answer, model_used = await ask_portfolio_assistant(question)

    if db is not None:
        try:
            db.add(ChatLog(question=question, answer=answer, model_used=model_used))
            db.commit()
        except Exception:
            db.rollback()

    return {"question": question, "answer": answer, "model": model_used}


# Optional static serving when Angular dist is built locally for single-port inspection
_DIST_DIR = Path(__file__).resolve().parent.parent / "frontend" / "dist" / "frontend" / "browser"
if _DIST_DIR.exists():
    @app.get("/{full_path:path}")
    def serve_spa(full_path: str):
        """Serve Angular built SPA files and fallback to index.html for client routing."""
        if full_path.startswith("api/"):
            raise HTTPException(status_code=404, detail="API route not found.")
        candidate = _DIST_DIR / full_path
        if full_path and candidate.is_file():
            return FileResponse(candidate)
        return FileResponse(_DIST_DIR / "index.html")
