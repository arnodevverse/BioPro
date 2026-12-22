"""Synchronous SQLAlchemy 2.0 engine and session factory helpers."""

from collections.abc import Iterator

from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import Session, sessionmaker

from ai_bio_lab.infrastructure.config import Settings, get_settings


def create_engine_from_settings(settings: Settings) -> Engine:
    """Create a SQLAlchemy Engine with pre-ping enabled to drop stale connections."""
    return create_engine(
        settings.database_url,
        pool_pre_ping=True,
        echo=False,
    )


def create_session_factory(engine: Engine) -> sessionmaker[Session]:
    """Create a configured sessionmaker for explicit transaction control.

    autoflush=False prevents implicit SQL flushes before queries, and
    expire_on_commit=False keeps loaded attributes readable after commit().
    """
    return sessionmaker(
        bind=engine,
        autoflush=False,
        expire_on_commit=False,
    )


_default_engine = create_engine_from_settings(get_settings())
SessionLocal = create_session_factory(_default_engine)


def get_db_session() -> Iterator[Session]:
    """Yield a short-lived database session and guarantee cleanup."""
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()
