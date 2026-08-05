import os
from typing import List, Optional
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str = "AttireIQ Backend"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/v1"
    ENVIRONMENT: str = "development"
    SECRET_KEY: str = "super_secret_jwt_key_change_in_production_987654321"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    ALGORITHM: str = "HS256"
    DATABASE_URL: str = "postgresql+asyncpg://attireiq_user:attireiq_password@localhost:5432/attireiq"
    REDIS_URL: str = "redis://localhost:6379/0"
    AWS_REGION: str = "ap-south-1"
    S3_BUCKET_NAME: str = "attireiq-garments-prod"
    BACKEND_CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://127.0.0.1:3000"
    ]

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", case_sensitive=True)

settings = Settings()
