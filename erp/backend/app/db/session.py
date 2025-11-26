"""数据库 Engine 与 Session 工厂。"""
from __future__ import annotations

from sqlmodel import Session, SQLModel, create_engine

from app.core.config import settings

connect_args = {"check_same_thread": False} if settings.database_url.startswith("sqlite") else {}
engine = create_engine(settings.database_url, connect_args=connect_args, echo=False)


def get_session() -> Session:
    with Session(engine) as session:
        yield session


def init_db() -> None:
    """在启动时确保基础表存在。"""

    SQLModel.metadata.create_all(bind=engine)
