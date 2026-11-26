"""Автоматическое создание таблиц для локальной разработки.

В продакшене используйте Alembic-миграции.
"""
from app.db.base import Base
from app.db.session import engine
from app.models.user import User  # noqa: F401  — регистрация моделей


async def init_db() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)