from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """应用配置"""
    # API配置
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "OpenClaw"
    VERSION: str = "1.0.0"
    
    # 安全配置
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # 数据库配置
    DATABASE_URL: str = "postgresql://user:password@localhost/openclaw"
    
    # Redis配置
    REDIS_URL: Optional[str] = "redis://localhost:6379"
    
    # Tushare Pro配置
    TUSHARE_TOKEN: Optional[str] = None
    TUSHARE_TIMEOUT: int = 10
    
    # CORS配置
    BACKEND_CORS_ORIGINS: list = ["*"]
    
    # 权限配置
    PERMISSION_LEVELS: dict = {
        "vip": 4,
        "standard": 3,
        "trial": 2,
        "public": 1
    }
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()