from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", env_prefix="PREPROC_")

    app_name: str = "Servicio de Preprocesamiento de Consultas Médicas"
    environment: str = "local"
    log_level: str = "INFO"

    redis_url: str = "redis://localhost:6379/0"
    postgres_dsn: str = "postgresql+psycopg://preproc:preproc@localhost:5432/preproc"

    spacy_model: str = "es_core_news_md"
    cache_ttl_seconds: int = 600

    apm_service_name: str = "preprocessor"
    apm_exporter_endpoint: str | None = None


@lru_cache
def get_settings() -> Settings:
    return Settings()

