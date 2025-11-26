"""集中化配置管理。"""
from __future__ import annotations

import os
import secrets
from functools import lru_cache

from pydantic import BaseModel, Field


class Settings(BaseModel):
    """简化版 settings，支持环境变量覆盖。"""

    app_name: str = Field(default_factory=lambda: os.getenv("APP_NAME", "Nova ERP"))
    environment: str = Field(default_factory=lambda: os.getenv("ENVIRONMENT", "dev"))
    database_url: str = Field(
        default_factory=lambda: os.getenv("DATABASE_URL", "sqlite:///./erp.db")
    )
    secret_key: str = Field(
        default_factory=lambda: os.getenv("SECRET_KEY", secrets.token_urlsafe(32))
    )
    access_token_expire_minutes: int = Field(
        default_factory=lambda: int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))
    )


@lru_cache
def get_settings() -> Settings:
    """在进程生命周期内缓存 settings，避免重复解析。"""

    return Settings()


settings = get_settings()
