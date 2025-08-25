from contextlib import asynccontextmanager
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import asyncio

from app.core.config import settings
from app.db.init_db import init_models
from app.core.deps import get_current_user
from app.routers import auth as auth_router
from app.routers import messages as msg_router
from app.realtime.manager import manager
from app.realtime.pubsub import subscribe_and_fanout

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Init tables
    await init_models()
    # Start Redis subscriber
    stop_event = asyncio.Event()
    task = asyncio.create_task(subscribe_and_fanout())
    try:
        yield
    finally:
        stop_event.set()
        task.cancel()
        with contextlib.suppress(Exception):
            await task

app = FastAPI(title="Chat API", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router.router)
app.include_router(msg_router.router)

@app.get("/health")
async def health():
    return {"status": "ok"}

# Authenticated WebSocket: pass ?token=...&room=global
@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket, token: str, room: str = "global"):
    # Lightweight token check (same as OAuth2PasswordBearer but for WS)
    from app.core.security import decode_token
    username = decode_token(token)
    if not username:
        await ws.accept()
        await ws.send_text("Unauthorized")
        await ws.close()
        return

    await manager.connect(room, ws)
    try:
        while True:
            data = await ws.receive_json()
            # Echo to client (optional; REST route also persists)
            await manager.broadcast(room, {"type": "typing", "user": username, "room": room})
    except WebSocketDisconnect:
        manager.disconnect(room, ws)
