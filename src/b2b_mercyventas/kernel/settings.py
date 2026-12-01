"""Configuración centralizada. Único lugar que lee entorno."""

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_env: str = Field(default="dev", alias="APP_ENV")
    app_port: int = Field(default=8000, alias="APP_PORT")
    app_secret_key: str = Field(default="change-me-in-local-env-only", alias="APP_SECRET_KEY")
    app_db_path: str = Field(default="/app/data/b2b_mercyventas.db", alias="APP_DB_PATH")
    app_log_level: str = Field(default="INFO", alias="APP_LOG_LEVEL")

    gsheet_spreadsheet_id: str = Field(default="", alias="GSHEET_SPREADSHEET_ID")
    gsheet_credentials_file: str = Field(
        default="/app/data/gsheet-service-account.json", alias="GSHEET_CREDENTIALS_FILE"
    )
    gsheet_sync_enabled: bool = Field(default=False, alias="GSHEET_SYNC_ENABLED")


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
