from sqlalchemy.ext.asyncio import AsyncEngine
from app.db.session import engine
from app.models.user import User  # noqa
from app.models.message import Message  # noqa
from app.db.base import Base

async def init_models() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
