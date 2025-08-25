from pydantic import BaseModel

class MessageCreate(BaseModel):
    content: str
    room: str = "global"

class MessageOut(BaseModel):
    id: int
    user_id: int
    content: str
    room: str
    created_at: str
