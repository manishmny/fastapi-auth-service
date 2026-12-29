from app.core.mongo import close_mongo, connect_mongo, get_database


async def connect_db():
    await connect_mongo()


async def close_db():
    await close_mongo()


def get_db():
    return get_database()
