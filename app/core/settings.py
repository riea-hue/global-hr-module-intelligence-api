import math as m

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Global HR Intelligence API"
    VERSION: str = "1.0.0"

    DEBUG: bool = True

    PROVIDER: str = "memory"
    DATASET_SOURCE_PATH: str = "data/global_hr_dataset_source_v1.json"

    API_BASE_URL: str = "http://127.0.0.1:8000"

    DATAVERSE_BASE_URL: str | None = None
    DATAVERSE_API_VERSION: str = "v9.2"
    DATAVERSE_TIMEOUT_SECONDS: int = 30

    SECURITY_ENABLED: bool = True
    DEFAULT_DEPARTMENT: str | None = None

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )
    API_BASE_URL: str = "http://127.0.0.1:8000"


settings = Settings()