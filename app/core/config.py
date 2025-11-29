import os
from typing import List
from pydantic import BaseSettings


class Settings(BaseSettings):
    # 项目配置
    PROJECT_NAME: str = "智能文件资源管理系统"
    PROJECT_VERSION: str = "1.0.0"
    PROJECT_DESCRIPTION: str = "一个智能文件资源管理系统，支持本地文件扫描、云端文件管理和AI智能分类"

    # API配置
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8  # 8 days

    # 数据库配置
    MONGODB_URL: str = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
    DATABASE_NAME: str = os.getenv("DATABASE_NAME", "filemanager")

    # 文件监控配置
    WATCH_DIRECTORIES: List[str] = os.getenv("WATCH_DIRECTORIES", "/watched_files").split(",")
    SCAN_INTERVAL: int = int(os.getenv("SCAN_INTERVAL", "30"))  # 扫描间隔(分钟)

    # Redis配置
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")

    # 日志配置
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")

    class Config:
        case_sensitive = True
        env_file = ".env"


settings = Settings()
