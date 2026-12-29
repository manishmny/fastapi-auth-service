from fastapi import APIRouter

from app.core.mongo import get_database
from app.core.redis import get_redis

router = APIRouter()


@router.get("")
async def health():
    mongo = await get_database().command("ping")
    redis = await get_redis().ping()

    return {
        "status": "ok",
        "services": {
            "mongo": mongo.get("ok") == 1,
            "redis": bool(redis),
        },
    }


@router.get("/mongo")
async def health_mongo():
    mongo = await get_database().command("ping")
    return {"status": "ok", "mongo": mongo.get("ok") == 1}


@router.get("/redis")
async def health_redis():
    redis = await get_redis().ping()
    return {"status": "ok", "redis": bool(redis)}
