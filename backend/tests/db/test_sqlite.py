"""Testy konfiguracji ścieżek, ochrony bazy i migracji SQLite."""

import pytest
from alembic import command
from alembic.config import Config
from pydantic import ValidationError
from sqlalchemy import inspect, text

from app.core.config import Settings
from app.db.session import create_sqlite_engine
from tests.conftest import ALEMBIC_CONFIG, _test_database_files


def test_test_configuration_uses_configured_test_database(test_settings: Settings) -> None:
    assert test_settings.environment == "test"
    assert test_settings.database_path == test_settings.test_database_path
    assert test_settings.database_path != test_settings.app_database_path


def test_settings_reject_app_and_test_database_collision(test_settings: Settings) -> None:
    with pytest.raises(ValidationError, match="bazy aplikacji i bazy testowej"):
        Settings(
            _env_file=None,
            environment="development",
            app_database_path=test_settings.app_database_path,
            test_database_path=test_settings.app_database_path,
            backend_host=test_settings.backend_host,
            backend_port=test_settings.backend_port,
            sqlite_busy_timeout_seconds=test_settings.sqlite_busy_timeout_seconds,
        )


def test_settings_require_environment(test_settings: Settings) -> None:
    with pytest.raises(ValidationError, match="environment"):
        Settings(
            _env_file=None,
            app_database_path=test_settings.app_database_path,
            test_database_path=test_settings.test_database_path,
            backend_host=test_settings.backend_host,
            backend_port=test_settings.backend_port,
            sqlite_busy_timeout_seconds=test_settings.sqlite_busy_timeout_seconds,
        )


def test_cleanup_guard_rejects_app_database_path(test_settings: Settings) -> None:
    with pytest.raises(RuntimeError, match="wyłącznie skonfigurowanej bazy testowej"):
        _test_database_files(test_settings, test_settings.app_database_path)


def test_cleanup_guard_rejects_non_test_mode(test_settings: Settings) -> None:
    non_test_settings = test_settings.model_copy(update={"environment": "development"})
    with pytest.raises(RuntimeError, match="wyłącznie w trybie testowym"):
        _test_database_files(non_test_settings)


def test_cleanup_guard_rejects_sidecar_resolved_outside_test_data(
    test_settings: Settings, monkeypatch: pytest.MonkeyPatch
) -> None:
    original_resolve = type(test_settings.test_database_path).resolve
    def resolve_sidecar(path, *args, **kwargs):
        if path.name == f"{test_settings.test_database_path.name}-wal":
            return test_settings.app_database_path.resolve()
        return original_resolve(path, *args, **kwargs)

    monkeypatch.setattr(type(test_settings.test_database_path), "resolve", resolve_sidecar)
    with pytest.raises(RuntimeError, match="sidecar wskazuje poza katalog test_data"):
        _test_database_files(test_settings)
    monkeypatch.setattr(type(test_settings.test_database_path), "resolve", original_resolve)


def test_test_database_has_foreign_keys_wal_and_applied_migration(
    migrated_test_settings: Settings,
) -> None:
    test_path = migrated_test_settings.database_path
    assert test_path == migrated_test_settings.test_database_path
    assert test_path != migrated_test_settings.app_database_path

    engine = create_sqlite_engine(
        test_path,
        timeout_seconds=migrated_test_settings.sqlite_busy_timeout_seconds,
    )
    try:
        with engine.connect() as connection:
            assert connection.execute(text("PRAGMA foreign_keys")).scalar_one() == 1
            assert connection.execute(text("PRAGMA journal_mode")).scalar_one().lower() == "wal"
            assert "alembic_version" in inspect(connection).get_table_names()
    finally:
        engine.dispose()


def test_alembic_upgrade_is_idempotent(migrated_test_settings: Settings) -> None:
    alembic_config = Config(str(ALEMBIC_CONFIG))
    alembic_config.attributes["settings"] = migrated_test_settings
    command.upgrade(alembic_config, "head")
    command.current(alembic_config)
