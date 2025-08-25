from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey, select
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.base import Base, TimestampMixin

class Message(TimestampMixin, Base):
    __tablename__ = "messages"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    content: Mapped[str] = mapped_column(String(2000))
    room: Mapped[str] = mapped_column(String(100), default="global", index=True)

    @staticmethod
    async def recent(db: AsyncSession, room: str = "global", limit: int = 50):
        res = await db.execute(
            select(Message).where(Message.room == room).order_by(Message.id.desc()).limit(limit)
        )
        return list(reversed(res.scalars().all()))
