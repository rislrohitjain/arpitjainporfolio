"""FastAPI application entrypoint for Arpit Jain's Portfolio."""

from contextlib import asynccontextmanager
from datetime import datetime, timezone
import json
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
    Subscriber,
)
from backend.ollama_service import active_llm_provider, ask_portfolio_assistant
from backend.seed import get_default_portfolio_dict, seed_database

_in_memory_inquiries: list[dict[str, Any]] = []
_in_memory_subscribers: list[dict[str, Any]] = []
_DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def _append_system_log(filename: str, record: dict[str, Any]) -> bool:
    """Persist a copy of submitted contact/subscriber records into local data/ JSONL."""
    try:
        _DATA_DIR.mkdir(parents=True, exist_ok=True)
        target = _DATA_DIR / filename
        with target.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(record, ensure_ascii=False) + "\n")
        return True
    except Exception:
        return False


class InquiryCreate(BaseModel):
    """Validated contact enquiry payload with honeypot spam check and consent."""

    name: str = Field(..., min_length=2, max_length=140)
    organization: str = Field(default="", max_length=160)
    phone: str = Field(default="", max_length=40)
    email: str = Field(default="", max_length=140)
    country: str = Field(default="India", max_length=100)
    category: str = Field(default="Job Opportunities", max_length=120)
    subject: str = Field(default="", max_length=220)
    service_topic: str = Field(..., min_length=2, max_length=120)
    message: str = Field(..., min_length=4, max_length=2000)
    consent: bool = Field(default=True)
    website: str = Field(default="", max_length=200)  # Honeypot anti-spam field


class SubscriberCreate(BaseModel):
    """Validated subscriber payload."""

    name: str = Field(default="", max_length=140)
    email: str = Field(..., min_length=5, max_length=160)
    phone: str = Field(default="", max_length=40)
    topic: str = Field(default="Audit & Compliance Updates", max_length=120)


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
    version="1.1.0",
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
        return {
            **fallback,
            "storage_mode": "in-memory-fallback",
            "counts": {
                "subscribers": len(_in_memory_subscribers),
                "inquiries": len(_in_memory_inquiries),
            },
        }

    profile = db.get(PortfolioProfile, 1)
    if profile is None:
        seed_database(db)
        profile = db.get(PortfolioProfile, 1)

    if profile is None:
        return {
            **fallback,
            "storage_mode": "in-memory-fallback",
            "counts": {
                "subscribers": len(_in_memory_subscribers),
                "inquiries": len(_in_memory_inquiries),
            },
        }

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
    subscriber_count = db.query(Subscriber).count()
    inquiry_count = db.query(ContactInquiry).count()

    return {
        "storage_mode": "postgresql",
        "db_name": settings.DB_NAME,
        "counts": {
            "subscribers": subscriber_count,
            "inquiries": inquiry_count,
        },
        "profile": {
            "id": profile.id,
            "full_name": profile.full_name,
            "headline": profile.headline,
            "positioning": fallback["profile"]["positioning"],
            "tagline": profile.tagline,
            "summary": profile.summary,
            "biography": fallback["profile"]["biography"],
            "experience_years": profile.experience_years,
            "location": profile.location,
            "work_location": fallback["profile"]["work_location"],
            "address": fallback["profile"]["address"],
            "google_maps_url": fallback["profile"]["google_maps_url"],
            "linkedin_url": fallback["profile"]["linkedin_url"],
            "linkedin_headline": fallback["profile"]["linkedin_headline"],
            "languages": fallback["profile"]["languages"],
            "map_coordinates": fallback["profile"]["map_coordinates"],
            "support_phone": profile.support_phone,
            "email": profile.email,
            "resume_pdf_url": fallback["profile"]["resume_pdf_url"],
            "opportunities": fallback["profile"]["opportunities"],
            "highlights": profile.highlights,
            "stats": profile.stats,
        },
        "services": fallback["services"],
        "service_disclaimer": fallback["service_disclaimer"],
        "blog_posts": fallback["blog_posts"],
        "analytics": {
            "ga_measurement_id": settings.GA_MEASUREMENT_ID,
            "google_site_verification": settings.GOOGLE_SITE_VERIFICATION,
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
    subscriber_count = len(_in_memory_subscribers)
    inquiry_count = len(_in_memory_inquiries)
    if db is not None and is_db_available():
        try:
            db.execute(text("SELECT 1"))
            db_ok = True
            subscriber_count = db.query(Subscriber).count()
            inquiry_count = db.query(ContactInquiry).count()
        except Exception:
            db_ok = False

    provider = active_llm_provider()
    return {
        "status": "ok",
        "db_type": settings.DB_TYPE,
        "db_name": settings.DB_NAME,
        "postgres_connected": db_ok,
        "ollama_model": settings.DEFAULT_OLLAMA_MODEL,
        "llm_provider": provider,
        "llm_configured": provider != "unconfigured-on-vercel",
        "support_phone": settings.SUPPORT_PHONE,
        "subscriber_count": subscriber_count,
        "inquiry_count": inquiry_count,
    }


@app.get("/api/portfolio")
def get_portfolio(db: Session | None = Depends(get_db)) -> dict[str, Any]:
    """Return full portfolio payload for the Angular SPA."""
    return _serialize_portfolio(db)


@app.get("/api/subscribers")
def list_subscribers(db: Session | None = Depends(get_db)) -> dict[str, Any]:
    """Return subscriber count and recent subscribers."""
    if db is None:
        return {
            "total": len(_in_memory_subscribers),
            "items": _in_memory_subscribers[-20:][::-1],
        }
    total = db.query(Subscriber).count()
    rows = db.query(Subscriber).order_by(Subscriber.created_at.desc()).limit(20).all()
    return {
        "total": total,
        "items": [
            {
                "id": s.id,
                "name": s.name,
                "email": s.email,
                "phone": s.phone,
                "topic": s.topic,
                "created_at": s.created_at.isoformat() if s.created_at else None,
            }
            for s in rows
        ],
    }


@app.post("/api/subscribers", status_code=201)
def create_subscriber(
    payload: SubscriberCreate,
    db: Session | None = Depends(get_db),
) -> dict[str, Any]:
    """Save a subscriber into PostgreSQL and local system JSONL log."""
    clean_email = payload.email.strip().lower()
    if "@" not in clean_email or "." not in clean_email.split("@")[-1]:
        raise HTTPException(status_code=422, detail="Please enter a valid email address.")

    now_iso = datetime.now(timezone.utc).isoformat()
    log_entry = {
        "name": payload.name.strip(),
        "email": clean_email,
        "phone": payload.phone.strip(),
        "topic": payload.topic.strip(),
        "created_at": now_iso,
    }

    if db is None:
        existing = next((s for s in _in_memory_subscribers if s["email"] == clean_email), None)
        if existing:
            existing.update(log_entry)
            _append_system_log("subscribers.jsonl", {**existing, "status": "updated"})
            return {
                **existing,
                "status": "updated",
                "total": len(_in_memory_subscribers),
                "persisted_to": "in-memory-fallback",
            }
        entry = {"id": len(_in_memory_subscribers) + 1, **log_entry}
        _in_memory_subscribers.append(entry)
        saved_file = _append_system_log("subscribers.jsonl", entry)
        return {
            **entry,
            "status": "created",
            "total": len(_in_memory_subscribers),
            "persisted_to": "in-memory-fallback",
            "saved_to_disk": saved_file,
        }

    existing_row = db.query(Subscriber).filter(Subscriber.email == clean_email).first()
    if existing_row is not None:
        if payload.name.strip():
            existing_row.name = payload.name.strip()
        if payload.phone.strip():
            existing_row.phone = payload.phone.strip()
        existing_row.topic = payload.topic.strip() or existing_row.topic
        db.commit()
        db.refresh(existing_row)
        saved_file = _append_system_log("subscribers.jsonl", {**log_entry, "id": existing_row.id, "status": "updated"})
        return {
            "id": existing_row.id,
            "name": existing_row.name,
            "email": existing_row.email,
            "topic": existing_row.topic,
            "status": "updated",
            "total": db.query(Subscriber).count(),
            "persisted_to": "postgresql",
            "saved_to_disk": saved_file,
        }

    record = Subscriber(
        name=payload.name.strip(),
        email=clean_email,
        phone=payload.phone.strip(),
        topic=payload.topic.strip() or "Audit & Compliance Updates",
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    saved_file = _append_system_log("subscribers.jsonl", {**log_entry, "id": record.id, "status": "created"})
    return {
        "id": record.id,
        "name": record.name,
        "email": record.email,
        "topic": record.topic,
        "status": "created",
        "total": db.query(Subscriber).count(),
        "persisted_to": "postgresql",
        "saved_to_disk": saved_file,
        "created_at": record.created_at.isoformat() if record.created_at else None,
    }


@app.get("/api/inquiries")
def list_inquiries(db: Session | None = Depends(get_db)) -> list[dict[str, Any]]:
    """Return recent contact inquiries from PostgreSQL or memory."""
    if db is None:
        return _in_memory_inquiries[-20:][::-1]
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
            "phone": r.phone,
            "email": r.email,
            "service_topic": r.service_topic,
            "message": r.message,
            "created_at": r.created_at.isoformat() if r.created_at else None,
        }
        for r in rows
    ]


@app.post("/api/inquiries", status_code=201)
def create_inquiry(
    payload: InquiryCreate,
    db: Session | None = Depends(get_db),
) -> dict[str, Any]:
    """Persist a new visitor contact inquiry to PostgreSQL and local system JSONL log."""
    if payload.website.strip():
        raise HTTPException(status_code=400, detail="Invalid submission.")
    if not payload.consent:
        raise HTTPException(status_code=422, detail="Consent is required to submit an enquiry.")

    now_iso = datetime.now(timezone.utc).isoformat()
    clean_data = {
        "name": payload.name.strip(),
        "organization": payload.organization.strip(),
        "phone": payload.phone.strip(),
        "email": payload.email.strip(),
        "country": payload.country.strip() or "India",
        "category": payload.category.strip() or "Job Opportunities",
        "subject": payload.subject.strip(),
        "service_topic": payload.service_topic.strip(),
        "message": payload.message.strip(),
        "consent_given": bool(payload.consent),
        "created_at": now_iso,
    }

    if db is None:
        entry = {
            "id": len(_in_memory_inquiries) + 1,
            **clean_data,
            "persisted_to": "in-memory-fallback",
        }
        _in_memory_inquiries.append(entry)
        saved_file = _append_system_log("contacts.jsonl", entry)
        return {**entry, "saved_to_disk": saved_file, "total": len(_in_memory_inquiries)}

    record = ContactInquiry(
        name=clean_data["name"],
        organization=clean_data["organization"],
        phone=clean_data["phone"],
        email=clean_data["email"],
        country=clean_data["country"],
        category=clean_data["category"],
        subject=clean_data["subject"],
        service_topic=clean_data["service_topic"],
        message=clean_data["message"],
        consent_given=clean_data["consent_given"],
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    saved_file = _append_system_log("contacts.jsonl", {**clean_data, "id": record.id})
    return {
        "id": record.id,
        "name": record.name,
        "organization": record.organization,
        "service_topic": record.service_topic,
        "created_at": record.created_at.isoformat() if record.created_at else None,
        "persisted_to": "postgresql",
        "saved_to_disk": saved_file,
        "total": db.query(ContactInquiry).count(),
    }


@app.post("/api/chat")
async def chat_with_assistant(
    payload: ChatRequest,
    db: Session | None = Depends(get_db),
) -> dict[str, Any]:
    """Answer visitor questions via LLM or prompt to connect with Arpit Jain on mobile."""
    question = payload.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Question cannot be empty.")

    answer, llm_available = await ask_portfolio_assistant(question)

    if db is not None:
        try:
            db.add(
                ChatLog(
                    question=question,
                    answer=answer,
                    model_used="llm" if llm_available else "mobile-connect",
                )
            )
            db.commit()
        except Exception:
            db.rollback()

    return {
        "question": question,
        "answer": answer,
        "llm_available": llm_available,
        "support_phone": settings.SUPPORT_PHONE,
    }


# Serve built Angular SPA when frontend/dist/frontend/browser exists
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
        if full_path and "." in full_path.rsplit("/", 1)[-1]:
            raise HTTPException(status_code=404, detail="Static asset not found.")
        return FileResponse(_DIST_DIR / "index.html")
