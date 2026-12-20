"""Fabryka i domyślna instancja aplikacji FastAPI."""

from __future__ import annotations

import logging
from contextlib import asynccontextmanager
from pathlib import Path
from typing import AsyncIterator

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles

from app.api.router import api_router
from app.core.config import Settings, get_settings
from app.core.errors import ApplicationError
from app.db.session import create_session_factory, create_sqlite_engine

logger = logging.getLogger("eiep")
PROJECT_ROOT = Path(__file__).resolve().parents[2]


def create_app(settings: Settings | None = None) -> FastAPI:
    """Utwórz aplikację; parametry można wstrzyknąć w testach."""
    active_settings = settings or get_settings()
    engine = create_sqlite_engine(
        active_settings.database_path,
        timeout_seconds=active_settings.sqlite_busy_timeout_seconds,
    )

    @asynccontextmanager
    async def lifespan(_: FastAPI) -> AsyncIterator[None]:
        try:
            yield
        finally:
            engine.dispose()

    application = FastAPI(title="EIEP API", version="0.1.0", lifespan=lifespan)
    application.state.settings = active_settings
    application.state.engine = engine
    application.state.session_factory = create_session_factory(engine)

    application.include_router(api_router, prefix="/api")

    @application.exception_handler(ApplicationError)
    async def application_error_handler(
        request: Request, exc: ApplicationError
    ) -> JSONResponse:
        del request
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": {"code": exc.code, "message": exc.message}},
        )

    @application.exception_handler(Exception)
    async def unexpected_error_handler(
        request: Request, exc: Exception
    ) -> JSONResponse:
        logger.exception("Nieobsłużony błąd żądania %s", request.url.path, exc_info=exc)
        return JSONResponse(
            status_code=500,
            content={"error": {"code": "internal_error", "message": "Wystąpił nieoczekiwany błąd."}},
        )

    frontend_dist = PROJECT_ROOT / "frontend" / "dist"
    if frontend_dist.is_dir():
        application.mount(
            "/",
            StaticFiles(directory=frontend_dist, html=True),
            name="frontend",
        )

    return application


