import logging
from typing import Optional

from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase

from app.core.config import settings

logger = logging.getLogger(__name__)

mongo_client: Optional[AsyncIOMotorClient] = None


async def connect_mongo() -> None:
    global mongo_client

    mongo_client = AsyncIOMotorClient(settings.mongo_url)
    await mongo_client.admin.command("ping")
    logger.info("MongoDB connected")


async def close_mongo() -> None:
    global mongo_client

    if mongo_client is not None:
        mongo_client.close()
        mongo_client = None
        logger.info("MongoDB connection closed")


def get_database() -> AsyncIOMotorDatabase:
    if mongo_client is None:
        raise RuntimeError("MongoDB client is not initialized")
    return mongo_client[settings.mongo_db]
