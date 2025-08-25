from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.deps import get_db, get_current_user
from app.models.message import Message
from app.schemas.message import MessageCreate, MessageOut
from app.realtime.pubsub import publish_message

router = APIRouter(prefix="/messages", tags=["messages"])

@router.get("", response_model=list[MessageOut])
async def list_messages(room: str = "global", limit: int = 50, db: AsyncSession = Depends(get_db)):
    msgs = await Message.recent(db, room=room, limit=limit)
    return [
        MessageOut(
            id=m.id, user_id=m.user_id, content=m.content, room=m.room, created_at=str(m.created_at)
        ) for m in msgs
    ]

@router.post("", response_model=MessageOut, status_code=201)
async def send_message(
    data: MessageCreate,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user),
):
    if not data.content.strip():
        raise HTTPException(400, "Empty message")
    m = Message(user_id=user.id, content=data.content, room=data.room)
    db.add(m)
    await db.commit()
    await db.refresh(m)
    await publish_message({"type": "message", "room": m.room, "user": user.username, "content": m.content, "id": m.id, "created_at": str(m.created_at)})
    return MessageOut(id=m.id, user_id=m.user_id, content=m.content, room=m.room, created_at=str(m.created_at))
