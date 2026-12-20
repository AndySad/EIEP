"""Centralna konfiguracja EIEP."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field, field_validator, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[3]
TEST_DATA_DIRECTORY = (PROJECT_ROOT / "test_data").resolve()


def _project_path(value: str | Path) -> Path:
    path = Path(value).expanduser()
    if not path.is_absolute():
        path = PROJECT_ROOT / path
    return path.resolve()


class Settings(BaseSettings):
    """Ustawienia wymagane z .env lub środowiska procesu."""

    model_config = SettingsConfigDict(
        env_prefix="EIEP_",
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8-sig",
        extra="ignore",
    )

    environment: Literal["development", "test", "production"]
    app_database_path: Path
    test_database_path: Path
    backend_host: str = Field(min_length=1)
    backend_port: int = Field(ge=1, le=65535)
    sqlite_busy_timeout_seconds: int = Field(gt=0)

    @field_validator("app_database_path", "test_database_path", mode="before")
    @classmethod
    def normalize_database_path(cls, value: str | Path) -> Path:
        return _project_path(value)

    @model_validator(mode="after")
    def validate_database_paths(self) -> "Settings":
        app_path = self.app_database_path.resolve()
        test_path = self.test_database_path.resolve()
        if app_path == test_path:
            raise ValueError("Ścieżka bazy aplikacji i bazy testowej musi być różna.")
        if not test_path.is_relative_to(TEST_DATA_DIRECTORY):
            raise ValueError("Ścieżka bazy testowej musi znajdować się w katalogu test_data.")
        self.app_database_path = app_path
        self.test_database_path = test_path
        return self

    @property
    def database_path(self) -> Path:
        """Ścieżka aktywnej bazy wynikająca z trybu aplikacji."""
        return self.test_database_path if self.environment == "test" else self.app_database_path

    def for_testing(self) -> "Settings":
        """Utwórz zwalidowaną konfigurację, której aktywną bazą jest baza testowa."""
        return Settings(
            _env_file=None,
            environment="test",
            app_database_path=self.app_database_path,
            test_database_path=self.test_database_path,
            backend_host=self.backend_host,
            backend_port=self.backend_port,
            sqlite_busy_timeout_seconds=self.sqlite_busy_timeout_seconds,
        )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Zwróć cache'owaną konfigurację procesu."""
    return Settings()
