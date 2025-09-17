from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Smart Web Assistant"
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    # HuggingFace & fallback keys
    HUGGINGFACEHUB_API_TOKEN: str | None = None
    SERPAPI_API_KEY: str | None = None

    # Prometheus settings
    METRICS_PATH: str = "/metrics"

    # Logging
    LOG_LEVEL: str = "INFO"   # 👈 added

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
