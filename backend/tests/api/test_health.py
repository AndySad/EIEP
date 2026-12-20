"""Test podstawowej komunikacji klienta z API."""

import asyncio

from httpx import ASGITransport, AsyncClient
from sqlalchemy import text

from app.main import create_app


def test_importing_factory_does_not_create_production_app() -> None:
    import app.main as factory_module

    assert not hasattr(factory_module, "app")


def test_health_endpoint_returns_frontend_contract(isolated_test_settings) -> None:
    application = create_app(isolated_test_settings)

    async def request_health():
        async with application.router.lifespan_context(application):
            with application.state.engine.connect() as connection:
                assert connection.execute(text("SELECT 1")).scalar_one() == 1
            async with AsyncClient(
                transport=ASGITransport(app=application),
                base_url="http://testserver",
            ) as client:
                return await client.get("/api/health")

    try:
        response = asyncio.run(request_health())
        assert response.status_code == 200
        assert response.json() == {"status": "ok"}
    finally:
        application.state.engine.dispose()
