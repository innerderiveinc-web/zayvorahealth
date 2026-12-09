from __future__ import annotations

from collections.abc import Generator
from contextvars import ContextVar

from sqlalchemy import create_engine, event, text
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import get_settings
from app.models.therapeutic import Base

_engine = None
_SessionLocal = None
_current_org_id: ContextVar[str | None] = ContextVar("current_org_id", default=None)


def set_rls_org_id(organization_id: str | None) -> None:
    """Bind the authenticated tenant organization ID for PostgreSQL RLS."""
    _current_org_id.set(str(organization_id) if organization_id else None)


def get_rls_org_id() -> str | None:
    return _current_org_id.get()


@event.listens_for(Session, "after_begin")
def _apply_pg_rls_context(session: Session, transaction, connection) -> None:  # noqa: ARG001
    """Enforce PostgreSQL transaction-local RLS tenant context when available."""
    org_id = _current_org_id.get()
    if org_id and connection.dialect.name == "postgresql":
        connection.execute(
            text("SELECT set_config('app.current_org_id', :org_id, true)"),
            {"org_id": org_id},
        )


def get_engine():
    global _engine
    if _engine is None:
        settings = get_settings()
        _engine = create_engine(settings.database_url, pool_pre_ping=True, future=True)
    return _engine


def get_session_factory() -> sessionmaker:
    global _SessionLocal
    if _SessionLocal is None:
        _SessionLocal = sessionmaker(bind=get_engine(), autoflush=False, autocommit=False, future=True)
    return _SessionLocal


def init_db() -> None:
    Base.metadata.create_all(bind=get_engine())


def get_db() -> Generator[Session, None, None]:
    session_factory = get_session_factory()
    db = session_factory()
    try:
        yield db
    finally:
        db.close()
        _current_org_id.set(None)


def reset_engine_cache() -> None:
    global _engine, _SessionLocal
    _engine = None
    _SessionLocal = None
