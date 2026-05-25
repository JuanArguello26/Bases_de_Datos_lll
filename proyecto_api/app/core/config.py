from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    PROJECT_NAME: str = "Sistema de Reservas de Espacios"
    PROJECT_VERSION: str = "1.0.0"
    PROJECT_DESCRIPTION: str = "API REST para la gestión de reservas de espacios universitarios"

    SERVER_HOST: str = "0.0.0.0"
    SERVER_PORT: int = 8000
    DEBUG: bool = True

    MONGO_URI: str = "mongodb://localhost:27017"
    MONGO_DATABASE: str = "reservas_espacios"
    MONGO_MAX_POOL_SIZE: int = 10
    MONGO_CONNECTION_TIMEOUT_MS: int = 5000

    API_V1_PREFIX: str = "/api/v1"


settings = Settings()
