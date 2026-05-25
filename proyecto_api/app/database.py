import logging
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from app.core.config import settings

logger = logging.getLogger(__name__)

client: AsyncIOMotorClient = None
db: AsyncIOMotorDatabase = None


async def connect_to_mongo():
    global client, db
    try:
        client = AsyncIOMotorClient(
            settings.MONGO_URI,
            maxPoolSize=settings.MONGO_MAX_POOL_SIZE,
            serverSelectionTimeoutMS=settings.MONGO_CONNECTION_TIMEOUT_MS,
        )
        db = client[settings.MONGO_DATABASE]
        await client.admin.command("ping")
        logger.info(
            "Connected to MongoDB at %s / %s",
            settings.MONGO_URI,
            settings.MONGO_DATABASE,
        )
    except Exception as e:
        logger.error("Failed to connect to MongoDB: %s", e)
        raise


async def close_mongo_connection():
    global client
    if client is not None:
        client.close()
        logger.info("MongoDB connection closed")


async def ping_database() -> bool:
    if client is None:
        return False
    try:
        await client.admin.command("ping")
        return True
    except Exception:
        return False


def get_database() -> AsyncIOMotorDatabase:
    return db
