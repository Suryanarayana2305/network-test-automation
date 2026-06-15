"""Application Configuration with Enhanced Settings"""
from typing import List, Optional
from functools import lru_cache
from pydantic_settings import BaseSettings
from pydantic import Field, validator
import os


class Settings(BaseSettings):
    """Application Settings with Enhanced Configuration"""
    
    # ====================
    # Application Config
    # ====================
    APP_NAME: str = "Network Test Automation Framework"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = Field(default=False, env="DEBUG")
    PYTHON_ENV: str = Field(default="development", env="PYTHON_ENV")
    
    # ====================
    # Server Configuration
    # ====================
    SERVER_HOST: str = Field(default="0.0.0.0", env="SERVER_HOST")
    SERVER_PORT: int = Field(default=8000, env="SERVER_PORT")
    RELOAD: bool = Field(default=False, env="RELOAD")
    WORKERS: int = Field(default=4, env="WORKERS")
    
    # ====================
    # Database Configuration
    # ====================
    DATABASE_URL: str = Field(default="sqlite:///./test.db", env="DATABASE_URL")
    DATABASE_POOL_SIZE: int = Field(default=10, env="DATABASE_POOL_SIZE")
    DATABASE_MAX_OVERFLOW: int = Field(default=20, env="DATABASE_MAX_OVERFLOW")
    DATABASE_POOL_TIMEOUT: int = Field(default=30, env="DATABASE_POOL_TIMEOUT")
    DATABASE_ECHO: bool = Field(default=False, env="DATABASE_ECHO")
    
    # ====================
    # Security Configuration
    # ====================
    SECRET_KEY: str = Field(default="your-super-secret-key-change-in-production", env="SECRET_KEY")
    ALGORITHM: str = Field(default="HS256", env="ALGORITHM")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=30, env="ACCESS_TOKEN_EXPIRE_MINUTES")
    REFRESH_TOKEN_EXPIRE_DAYS: int = Field(default=7, env="REFRESH_TOKEN_EXPIRE_DAYS")
    ENCRYPTION_KEY: str = Field(default="", env="ENCRYPTION_KEY")
    
    # Password Policy
    MIN_PASSWORD_LENGTH: int = Field(default=8, env="MIN_PASSWORD_LENGTH")
    REQUIRE_UPPERCASE: bool = Field(default=True, env="REQUIRE_UPPERCASE")
    REQUIRE_NUMBERS: bool = Field(default=True, env="REQUIRE_NUMBERS")
    REQUIRE_SPECIAL_CHARS: bool = Field(default=True, env="REQUIRE_SPECIAL_CHARS")
    
    # ====================
    # CORS Configuration
    # ====================
    CORS_ORIGINS: List[str] = Field(
        default=["http://localhost:3000", "http://localhost:8000"],
        env="CORS_ORIGINS"
    )
    CORS_ALLOW_CREDENTIALS: bool = Field(default=True, env="CORS_ALLOW_CREDENTIALS")
    CORS_ALLOW_METHODS: List[str] = Field(default=["*"], env="CORS_ALLOW_METHODS")
    CORS_ALLOW_HEADERS: List[str] = Field(default=["*"], env="CORS_ALLOW_HEADERS")
    
    # ====================
    # Rate Limiting
    # ====================
    RATE_LIMIT_ENABLED: bool = Field(default=True, env="RATE_LIMIT_ENABLED")
    RATE_LIMIT_REQUESTS: int = Field(default=100, env="RATE_LIMIT_REQUESTS")
    RATE_LIMIT_PERIOD_SECONDS: int = Field(default=60, env="RATE_LIMIT_PERIOD_SECONDS")
    
    # ====================
    # Email Configuration
    # ====================
    SMTP_SERVER: str = Field(default="smtp.gmail.com", env="SMTP_SERVER")
    SMTP_PORT: int = Field(default=587, env="SMTP_PORT")
    SMTP_USER: str = Field(default="", env="SMTP_USER")
    SMTP_PASSWORD: str = Field(default="", env="SMTP_PASSWORD")
    SMTP_FROM: str = Field(default="noreply@network-test-automation.com", env="SMTP_FROM")
    SMTP_TLS: bool = Field(default=True, env="SMTP_TLS")
    
    # ====================
    # Webhook Configuration
    # ====================
    WEBHOOK_ENABLED: bool = Field(default=False, env="WEBHOOK_ENABLED")
    WEBHOOK_URL: str = Field(default="", env="WEBHOOK_URL")
    WEBHOOK_SECRET: str = Field(default="", env="WEBHOOK_SECRET")
    
    # ====================
    # SSH Configuration
    # ====================
    SSH_TIMEOUT: int = Field(default=30, env="SSH_TIMEOUT")
    SSH_PORT: int = Field(default=22, env="SSH_PORT")
    SSH_KEY_TYPE: str = Field(default="rsa", env="SSH_KEY_TYPE")
    SSH_BANNER_TIMEOUT: int = Field(default=15, env="SSH_BANNER_TIMEOUT")
    SSH_AUTH_TIMEOUT: int = Field(default=20, env="SSH_AUTH_TIMEOUT")
    
    # ====================
    # Scheduler Configuration
    # ====================
    SCHEDULER_ENABLED: bool = Field(default=True, env="SCHEDULER_ENABLED")
    SCHEDULER_INTERVAL_MINUTES: int = Field(default=60, env="SCHEDULER_INTERVAL_MINUTES")
    SCHEDULER_TIMEZONE: str = Field(default="UTC", env="SCHEDULER_TIMEZONE")
    
    # ====================
    # Redis Configuration
    # ====================
    REDIS_ENABLED: bool = Field(default=True, env="REDIS_ENABLED")
    REDIS_URL: str = Field(default="redis://localhost:6379/0", env="REDIS_URL")
    REDIS_CACHE_TTL_SECONDS: int = Field(default=300, env="REDIS_CACHE_TTL_SECONDS")
    
    # ====================
    # Logging Configuration
    # ====================
    LOG_LEVEL: str = Field(default="INFO", env="LOG_LEVEL")
    LOG_FORMAT: str = Field(default="json", env="LOG_FORMAT")  # "json" or "text"
    LOG_FILE: Optional[str] = Field(default=None, env="LOG_FILE")
    LOG_MAX_BYTES: int = Field(default=10485760, env="LOG_MAX_BYTES")  # 10MB
    LOG_BACKUP_COUNT: int = Field(default=10, env="LOG_BACKUP_COUNT")
    
    # ====================
    # DevNet Sandbox
    # ====================
    DEVNET_ENABLED: bool = Field(default=False, env="DEVNET_ENABLED")
    DEVNET_ALWAYS_ON_HOST: str = Field(default="", env="DEVNET_ALWAYS_ON_HOST")
    DEVNET_USERNAME: str = Field(default="", env="DEVNET_USERNAME")
    DEVNET_PASSWORD: str = Field(default="", env="DEVNET_PASSWORD")
    
    # ====================
    # AI Configuration
    # ====================
    AI_ENABLED: bool = Field(default=False, env="AI_ENABLED")
    OPENAI_API_KEY: str = Field(default="", env="OPENAI_API_KEY")
    OPENAI_MODEL: str = Field(default="gpt-4", env="OPENAI_MODEL")
    
    # ====================
    # S3 Configuration
    # ====================
    S3_ENABLED: bool = Field(default=False, env="S3_ENABLED")
    AWS_ACCESS_KEY_ID: str = Field(default="", env="AWS_ACCESS_KEY_ID")
    AWS_SECRET_ACCESS_KEY: str = Field(default="", env="AWS_SECRET_ACCESS_KEY")
    AWS_S3_BUCKET: str = Field(default="", env="AWS_S3_BUCKET")
    AWS_REGION: str = Field(default="us-east-1", env="AWS_REGION")
    
    # ====================
    # Error Tracking
    # ====================
    SENTRY_ENABLED: bool = Field(default=False, env="SENTRY_ENABLED")
    SENTRY_DSN: str = Field(default="", env="SENTRY_DSN")
    
    # ====================
    # Feature Flags
    # ====================
    FEATURE_WEBSOCKET: bool = Field(default=True, env="FEATURE_WEBSOCKET")
    FEATURE_ANALYTICS: bool = Field(default=True, env="FEATURE_ANALYTICS")
    FEATURE_AI_ASSISTANT: bool = Field(default=False, env="FEATURE_AI_ASSISTANT")
    FEATURE_MULTI_TENANCY: bool = Field(default=False, env="FEATURE_MULTI_TENANCY")
    
    @validator('LOG_LEVEL')
    def validate_log_level(cls, v):
        """Validate log level"""
        valid_levels = ['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL']
        if v.upper() not in valid_levels:
            raise ValueError(f"LOG_LEVEL must be one of {valid_levels}")
        return v.upper()
    
    @validator('PYTHON_ENV')
    def validate_env(cls, v):
        """Validate environment"""
        valid_envs = ['development', 'staging', 'production', 'testing']
        if v.lower() not in valid_envs:
            raise ValueError(f"PYTHON_ENV must be one of {valid_envs}")
        return v.lower()
    
    @validator('SECRET_KEY')
    def validate_secret_key(cls, v):
        """Validate secret key in production"""
        if os.getenv('PYTHON_ENV', 'development') == 'production':
            if len(v) < 32:
                raise ValueError("SECRET_KEY must be at least 32 characters in production")
            if v == "your-super-secret-key-change-in-production":
                raise ValueError("SECRET_KEY must be changed in production")
        return v
    
    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    """Get application settings"""
    return Settings()
