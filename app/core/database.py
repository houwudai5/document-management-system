from motor.motor_asyncio import AsyncIOMotorClient
from app.core.config import settings
from pymongo import MongoClient
import logging

# 配置日志
logging.basicConfig(level=getattr(logging, settings.LOG_LEVEL))
logger = logging.getLogger(__name__)

class Database:
    client: AsyncIOMotorClient = None
    sync_client: MongoClient = None

db = Database()

async def connect_to_mongo():
    """连接到MongoDB数据库"""
    try:
        logger.info(f"正在连接到MongoDB: {settings.MONGODB_URL}")
        db.client = AsyncIOMotorClient(settings.MONGODB_URL)
        db.sync_client = MongoClient(settings.MONGODB_URL)
        
        # 测试连接
        await db.client.admin.command('ping')
        logger.info("MongoDB连接成功")
    except Exception as e:
        logger.error(f"MongoDB连接失败: {e}")
        raise e

async def close_mongo_connection():
    """关闭MongoDB数据库连接"""
    if db.client:
        db.client.close()
        logger.info("MongoDB连接已关闭")

def get_database():
    """获取数据库实例"""
    return db.client[settings.DATABASE_NAME]

def get_sync_database():
    """获取同步数据库实例"""
    return db.sync_client[settings.DATABASE_NAME]
