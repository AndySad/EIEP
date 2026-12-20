"""Entry point Uvicorna; importowanie app.main nie tworzy aplikacji."""

from app.main import create_app

app = create_app()
