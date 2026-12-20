"""Fixture'y testowe korzystające z konfiguracji centralnej i plikowego SQLite."""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

import pytest
from alembic import command
from alembic.config import Config

from app.core.config import PROJECT_ROOT, Settings, get_settings

ALEMBIC_CONFIG = Path(__file__).resolve().parents[1] / "alembic.ini"


def _test_database_files(
    settings: Settings, requested_path: str | Path | None = None
) -> tuple[Path, ...]:
    """Zweryfikuj cel sprzątania przed zwróceniem plików do usunięcia."""
    app_database = settings.app_database_path.resolve()
    test_database = settings.test_database_path.resolve()
    test_directory = (PROJECT_ROOT / "test_data").resolve()

    if settings.environment != "test":
        raise RuntimeError("Odmowa: sprzątanie jest dozwolone wyłącznie w trybie testowym.")
    if app_database == test_database:
        raise RuntimeError("Odmowa: baza testowa wskazuje na bazę aplikacji.")
    if not test_database.is_relative_to(test_directory):
        raise RuntimeError("Odmowa: baza testowa znajduje się poza katalogiem test_data.")

    target = test_database if requested_path is None else Path(requested_path).resolve()
    if target != test_database or target == app_database:
        raise RuntimeError("Odmowa: sprzątanie może dotyczyć wyłącznie skonfigurowanej bazy testowej.")

    candidates = tuple(
        candidate.resolve()
        for candidate in (
            test_database,
            Path(f"{test_database}-wal"),
            Path(f"{test_database}-shm"),
            Path(f"{test_database}-journal"),
        )
    )
    if any(not candidate.is_relative_to(test_directory) for candidate in candidates):
        raise RuntimeError("Odmowa: plik bazy lub sidecar wskazuje poza katalog test_data.")
    protected = {
        app_database,
        Path(f"{app_database}-wal").resolve(),
        Path(f"{app_database}-shm").resolve(),
        Path(f"{app_database}-journal").resolve(),
    }
    if any(candidate in protected for candidate in candidates):
        raise RuntimeError("Odmowa: cel sprzątania koliduje z bazą aplikacji lub jej plikami SQLite.")
    return candidates


def cleanup_test_database(settings: Settings, requested_path: str | Path | None = None) -> None:
    """Usuń bazę testową oraz jej sidecary po pełnej walidacji ścieżek."""
    for candidate in _test_database_files(settings, requested_path):
        if candidate.exists():
            candidate.unlink()


@pytest.fixture
def test_settings() -> Settings:
    """Załaduj centralne ustawienia i przełącz aktywną bazę na testową."""
    return get_settings().for_testing()


@pytest.fixture
def isolated_test_settings(test_settings: Settings) -> Iterator[Settings]:
    """Przygotuj i posprzątaj wyłącznie skonfigurowaną bazę testową."""
    cleanup_test_database(test_settings)
    try:
        yield test_settings
    finally:
        cleanup_test_database(test_settings)


@pytest.fixture
def migrated_test_settings(isolated_test_settings: Settings) -> Iterator[Settings]:
    """Wykonaj rzeczywiste migracje Alembic na plikowej bazie testowej."""
    alembic_config = Config(str(ALEMBIC_CONFIG))
    alembic_config.attributes["settings"] = isolated_test_settings
    command.upgrade(alembic_config, "head")
    yield isolated_test_settings
