import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    ENV: str = os.getenv("ENV", "development")
    DEBUG: bool = os.getenv("DEBUG", "true").lower() == "true"
    API_PORT: int = int(os.getenv("API_PORT", "8092"))
    GATEWAY_PORT: int = int(os.getenv("GATEWAY_PORT", "8086"))
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///scoutforge.db")
    JWT_SECRET: str = os.getenv("JWT_SECRET", "scoutforge_jwt_secret_dev_32_bytes_min")
    ALGORITHM: str = "HS256"
    SIMULATE: bool = os.getenv("SIMULATE", "true").lower() == "true"
    DEFAULT_TENANT_ID: str = "acme-growth"
    FIRECRAN_API_KEY: str = os.getenv("FIRECRAWL_API_KEY", "mock_firecrawl_key")
    TAVILY_API_KEY: str = os.getenv("TAVILY_API_KEY", "mock_tavily_key")
    REFUSAL_CONFIDENCE_THRESHOLD: float = 0.25

settings = Settings()
