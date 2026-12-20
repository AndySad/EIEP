"""Środowisko migracji korzystające z konfiguracji aplikacji."""

from __future__ import annotations

from logging.config import fileConfig

from alembic import context
from sqlalchemy.engine import Connection

from app.core.config import Settings, get_settings
from app.db.base import Base
from app.db.session import create_sqlite_engine, sqlite_url

config = context.config
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata


def migration_settings() -> Settings:
    supplied = config.attributes.get("settings")
    return supplied if isinstance(supplied, Settings) else get_settings()


def run_migrations_offline() -> None:
    settings = migration_settings()
    context.configure(
        url=sqlite_url(settings.database_path).render_as_string(hide_password=False),
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
    )
    with context.begin_transaction():
        context.run_migrations()


def do_run_migrations(connection: Connection) -> None:
    context.configure(connection=connection, target_metadata=target_metadata, compare_type=True)
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    settings = migration_settings()
    engine = create_sqlite_engine(
        settings.database_path,
        timeout_seconds=settings.sqlite_busy_timeout_seconds,
    )
    try:
        with engine.connect() as connection:
            do_run_migrations(connection)
    finally:
        engine.dispose()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
