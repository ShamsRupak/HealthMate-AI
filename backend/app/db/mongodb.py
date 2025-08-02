"""
MongoDB connection and database management
"""

from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)

class DataBase:
    client: AsyncIOMotorClient = None
    database: AsyncIOMotorDatabase = None


db = DataBase()


async def connect_to_mongo():
    """Create database connection"""
    logger.info("Connecting to MongoDB...")
    db.client = AsyncIOMotorClient(settings.MONGODB_URL)
    db.database = db.client[settings.MONGODB_DB_NAME]
    logger.info("Connected to MongoDB successfully!")


async def close_mongo_connection():
    """Close database connection"""
    logger.info("Closing MongoDB connection...")
    db.client.close()
    logger.info("MongoDB connection closed!")


async def get_database() -> AsyncIOMotorDatabase:
    """Get database instance"""
    return db.database
