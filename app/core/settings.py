from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Global HR Intelligence API"
    VERSION: str = "1.0.0"
    ENVIRONMENT: str = "development"
    DEBUG: bool = False

    PROVIDER: str = "memory"
    DATASET_SOURCE_PATH: str = "data/global_hr_dataset_source_v1.json"
    METADATA_DIR: str = "metadata"
    API_BASE_URL: str = "http://127.0.0.1:8000"

    DATAVERSE_BASE_URL: str | None = None
    DATAVERSE_API_VERSION: str = "v9.2"
    DATAVERSE_TIMEOUT_SECONDS: int = 30

    SECURITY_ENABLED: bool = True
    DEMO_MODE: bool = True
    DEFAULT_DEPARTMENT: str | None = None
    ENTRA_TENANT_ID: str | None = None
    ENTRA_AUDIENCE: str | None = None
    ENTRA_ISSUER: str | None = None
    ENTRA_JWKS_URL: str | None = None
    JWT_PUBLIC_KEY: str | None = None
    JWT_ALGORITHMS: str = "RS256"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def is_production(self) -> bool:
        return self.ENVIRONMENT.casefold() == "production"

    @property
    def demo_mode_active(self) -> bool:
        return self.DEMO_MODE and not self.is_production

    @property
    def entra_issuer(self) -> str | None:
        if self.ENTRA_ISSUER:
            return self.ENTRA_ISSUER
        if self.ENTRA_TENANT_ID:
            return f"https://login.microsoftonline.com/{self.ENTRA_TENANT_ID}/v2.0"
        return None


settings = Settings()
