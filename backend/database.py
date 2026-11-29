"""Database engine, session management, and Postgres connectivity helpers."""

import logging
import os
from collections.abc import Generator
from sqlalchemy import create_engine, text
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker
from sqlalchemy.pool import NullPool

from backend.config import get_settings

logger = logging.getLogger(__name__)


class Base(DeclarativeBase):
    """SQLAlchemy declarative base class."""


_engine = None
_SessionLocal = None
_db_available: bool = False


def init_database() -> bool:
    """Initialize SQLAlchemy engine and create tables if PostgreSQL is reachable."""
    global _engine, _SessionLocal, _db_available
    settings = get_settings()

    if not settings.ENABLE_POSTGRES:
        logger.info("ENABLE_POSTGRES is false; running in static/in-memory mode.")
        _db_available = False
        return False

    # On serverless Vercel without an explicit external DATABASE_URL, skip localhost connect.
    if os.getenv("VERCEL") and not settings.DATABASE_URL:
        logger.info("Running on Vercel without DATABASE_URL; using built-in portfolio seed data.")
        _db_available = False
        return False

    try:
        connect_args = {"connect_timeout": 4}
        _engine = create_engine(
            settings.postgres_dsn,
            pool_pre_ping=True,
            poolclass=NullPool if os.getenv("VERCEL") else None,
            connect_args=connect_args,
        )
        with _engine.connect() as conn:
            conn.execute(text("SELECT 1"))

        from backend import models  # noqa: F401
        Base.metadata.create_all(bind=_engine)
        with _engine.begin() as conn:
            conn.execute(text("ALTER TABLE contact_inquiries ADD COLUMN IF NOT EXISTS country VARCHAR(100) DEFAULT 'India'"))
            conn.execute(text("ALTER TABLE contact_inquiries ADD COLUMN IF NOT EXISTS category VARCHAR(120) DEFAULT 'Job Opportunities'"))
            conn.execute(text("ALTER TABLE contact_inquiries ADD COLUMN IF NOT EXISTS subject VARCHAR(220) DEFAULT ''"))
            conn.execute(text("ALTER TABLE contact_inquiries ADD COLUMN IF NOT EXISTS consent_given BOOLEAN DEFAULT TRUE"))
        _SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=_engine)
        _db_available = True
        logger.info("Connected to PostgreSQL database '%s' at %s:%s", settings.DB_NAME, settings.DB_HOST, settings.DB_PORT)
        return True
    except Exception as exc:
        logger.warning("PostgreSQL unavailable (%s); falling back to in-memory seed store.", exc)
        _engine = None
        _SessionLocal = None
        _db_available = False
        return False


def is_db_available() -> bool:
    """Return whether PostgreSQL is active and connected."""
    return _db_available


def get_db() -> Generator[Session | None, None, None]:
    """FastAPI dependency yielding a database session or None in fallback mode."""
    if not _db_available or _SessionLocal is None:
        yield None
        return
    db = _SessionLocal()
    try:
        yield db
    finally:
        db.close()
