"""Wspólne tworzenie silnika SQLite i sesji SQLAlchemy 2."""

from __future__ import annotations

from collections.abc import Generator
from pathlib import Path

from fastapi import Request
from sqlalchemy import Engine, URL, create_engine, event
from sqlalchemy.orm import Session, sessionmaker


def sqlite_url(database_path: Path) -> URL:
    """Zbuduj URL SQLite z bezwzględnej ścieżki plikowej."""
    return URL.create("sqlite", database=str(database_path.resolve()))


def create_sqlite_engine(database_path: Path, *, timeout_seconds: int) -> Engine:
    """Utwórz silnik SQLite z kluczami obcymi, WAL i timeoutem blokady."""
    resolved_path = database_path.resolve()
    resolved_path.parent.mkdir(parents=True, exist_ok=True)
    engine = create_engine(
        sqlite_url(resolved_path),
        connect_args={"check_same_thread": False, "timeout": timeout_seconds},
        pool_pre_ping=True,
    )

    @event.listens_for(engine, "connect")
    def configure_sqlite(dbapi_connection: object, connection_record: object) -> None:
        del connection_record
        cursor = dbapi_connection.cursor()  # type: ignore[attr-defined]
        try:
            cursor.execute("PRAGMA foreign_keys=ON")
            cursor.execute("PRAGMA journal_mode=WAL")
        finally:
            cursor.close()

    return engine


def create_session_factory(engine: Engine) -> sessionmaker[Session]:
    """Zwróć fabrykę sesji z transakcjami zarządzanymi przez SQLAlchemy."""
    return sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


def get_db_session(request: Request) -> Generator[Session, None, None]:
    """Udostępnij sesję żądaniu i wycofaj otwartą transakcję przy błędzie."""
    session_factory = request.app.state.session_factory
    session = session_factory()
    try:
        yield session
        if session.in_transaction():
            session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()
