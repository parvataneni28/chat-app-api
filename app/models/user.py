from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, select
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.base import Base, TimestampMixin

class User(TimestampMixin, Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, index=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String(255))

    @staticmethod
    async def get_by_username(db: AsyncSession, username: str) -> "User | None":
        res = await db.execute(select(User).where(User.username == username))
        return res.scalar_one_or_none()
