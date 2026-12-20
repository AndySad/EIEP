"""Wspólna baza metadanych dla modeli z przyszłych modułów."""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Bazowa klasa modeli SQLAlchemy."""
