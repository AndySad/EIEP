"""Uruchamianie Uvicorna z centralnych ustawień EIEP."""

import uvicorn

from app.core.config import get_settings


def main() -> None:
    settings = get_settings()
    uvicorn.run(
        "app.asgi:app",
        host=settings.backend_host,
        port=settings.backend_port,
        reload=settings.environment == "development",
    )


if __name__ == "__main__":
    main()
