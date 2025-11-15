from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    # App
    APP_NAME: str = "MedInsight API"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = False
    
    # Security
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    MFA_ISSUER: str = "MedInsight"
    
    # Database
    DATABASE_URL: str = "sqlite:///./medinsight.db"
    DB_POOL_SIZE: int = 10
    DB_MAX_OVERFLOW: int = 20
    
    # CORS
    CORS_ORIGINS: list[str] = ["http://localhost:3000", "http://localhost:5173"]
    
    # File Upload
    MAX_FILE_SIZE: int = 30 * 1024 * 1024  # 30MB
    ALLOWED_EXTENSIONS: list[str] = [".pdf", ".txt", ".hl7", ".docx", ".json", ".xml"]
    UPLOAD_DIR: str = "./uploads"
    
    # Encryption
    ENCRYPTION_KEY: str  # 32-byte key for AES-256
    
    # AI Service
    AI_SERVICE_URL: Optional[str] = None
    AI_SERVICE_TIMEOUT: int = 10
    
    # Redis (for Celery)
    REDIS_URL: str = "redis://localhost:6379/0"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()

