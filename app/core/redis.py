import redis.asyncio as aioredis
import logging
from typing import Optional

from app.core.config import settings

logger = logging.getLogger(__name__)

redis_client: Optional[aioredis.Redis] = None

async def connect_redis():
    global redis_client

    redis_client = aioredis.from_url(
        settings.redis_url,
        password=settings.redis_password or None,
        encoding="utf-8",
        decode_responses=True,
        max_connections=20,
    )
    await redis_client.ping()
    logger.info("Redis connected")

async def close_redis():
    global redis_client

    if redis_client:
        await redis_client.aclose()
        logger.info("Redis connection closed")
        redis_client = None

def get_redis() -> aioredis.Redis:
    if redis_client is None:
        raise RuntimeError("Redis client is not initialized")
    return redis_client

# ── Helper: JWT token blacklist ────────────────
async def blacklist_token(token: str, expire_seconds: int):
    """Call on logout — blacklists the JWT until it expires"""
    await get_redis().setex(f"blacklist:{token}", expire_seconds, "1")

async def is_token_blacklisted(token: str) -> bool:
    return await get_redis().exists(f"blacklist:{token}") > 0

# ── Helper: generic cache ─────────────────────
async def cache_set(key: str, value: str, ttl: int = 300):
    """Set a cache value with TTL in seconds (default 5 min)"""
    await get_redis().setex(key, ttl, value)

async def cache_get(key: str) -> Optional[str]:
    return await get_redis().get(key)

async def cache_delete(key: str):
    await get_redis().delete(key)

# ── Helper: rate limiting ─────────────────────
async def check_rate_limit(key: str, max_attempts: int, window: int) -> bool:
    """Returns True if within limit, False if exceeded"""
    redis = get_redis()
    count = await redis.incr(key)
    if count == 1:
        await redis.expire(key, window)
    return count <= max_attempts
