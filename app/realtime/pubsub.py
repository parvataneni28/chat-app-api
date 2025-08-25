import asyncio
import json
import redis.asyncio as redis
from app.core.config import settings
from app.realtime.manager import manager

_redis: redis.Redis | None = None

async def get_redis() -> redis.Redis:
    global _redis
    if _redis is None:
        _redis = redis.from_url(settings.REDIS_URL, decode_responses=True)
    return _redis

CHANNEL = "chat_messages"

async def publish_message(payload: dict):
    r = await get_redis()
    await r.publish(CHANNEL, json.dumps(payload))

async def subscribe_and_fanout():
    r = await get_redis()
    pubsub = r.pubsub()
    await pubsub.subscribe(CHANNEL)
    async for msg in pubsub.listen():
        if msg is None or msg.get("type") != "message":
            continue
        data = json.loads(msg["data"])
        room = data.get("room", "global")
        await manager.broadcast(room, data)
