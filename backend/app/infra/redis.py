from __future__ import annotations

import json
import hashlib
from contextlib import asynccontextmanager
from typing import AsyncIterator, Any

import redis.asyncio as redis

from app.config import get_settings

settings = get_settings()

_redis_client: redis.Redis | None = None


def get_redis() -> redis.Redis:
    global _redis_client
    if _redis_client is None:
        _redis_client = redis.from_url(settings.redis_url, encoding="utf-8", decode_responses=True)
    return _redis_client


def make_cache_key(payload: dict[str, Any]) -> str:
    raw = json.dumps(payload, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


async def cache_set(key: str, value: dict[str, Any], ttl_seconds: int | None = None) -> None:
    client = get_redis()
    ttl = ttl_seconds or settings.cache_ttl_seconds
    await client.setex(key, ttl, json.dumps(value, ensure_ascii=False))


async def cache_get(key: str) -> dict[str, Any] | None:
    client = get_redis()
    if data := await client.get(key):
        return json.loads(data)
    return None


@asynccontextmanager
async def redis_pipeline() -> AsyncIterator[redis.client.Pipeline]:
    client = get_redis()
    pipe = client.pipeline()
    try:
        yield pipe
    finally:
        await pipe.reset()

