import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from beanie import init_beanie

from app.core.mongo import close_mongo, connect_mongo, get_database
from app.core.redis import close_redis, connect_redis
from app.models.user import User
from app.models.item import Item
from app.routers import auth, items, health

logging.basicConfig(level=logging.INFO)

@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_mongo()
    await connect_redis()
    await init_beanie(database=get_database(), document_models=[User, Item])
    yield
    await close_redis()
    await close_mongo()

app = FastAPI(title="Linxed Core Backend", lifespan=lifespan)
app.include_router(health.router, prefix="/health", tags=["health"])
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(items.router, prefix="/items", tags=["items"])
