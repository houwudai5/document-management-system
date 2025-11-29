from typing import List, Optional
from app.models.log_model import SystemLog, SystemLogCreate
from app.core.database import get_database
from datetime import datetime, timedelta

class LogService:
    """日志服务"""
    
    def __init__(self, db):
        self.db = db
    
    async def create_log(self, log_create: SystemLogCreate) -> SystemLog:
        """创建系统日志"""
        log_dict = log_create.dict()
        log_dict["timestamp"] = datetime.utcnow()
        
        result = await self.db.system_logs.insert_one(log_dict)
        created_log = await self.db.system_logs.find_one({"_id": result.inserted_id})
        
        return SystemLog(**created_log)
    
    async def get_log_by_id(self, log_id: str) -> Optional[SystemLog]:
        """根据ID获取日志"""
        from bson import ObjectId
        
        if not ObjectId.is_valid(log_id):
            return None
            
        log_data = await self.db.system_logs.find_one({"_id": ObjectId(log_id)})
        if not log_data:
            return None
            
        return SystemLog(**log_data)
    
    async def get_logs(self, skip: int = 0, limit: int = 100, level: Optional[str] = None, module: Optional[str] = None) -> List[SystemLog]:
        """获取日志列表"""
        query = {}
        
        if level:
            query["level"] = level
        if module:
            query["module"] = module
        
        logs_data = await self.db.system_logs.find(query).skip(skip).limit(limit).to_list(length=limit)
        return [SystemLog(**log_data) for log_data in logs_data]
    
    async def delete_log(self, log_id: str) -> bool:
        """删除单条日志"""
        from bson import ObjectId
        
        if not ObjectId.is_valid(log_id):
            return False
            
        result = await self.db.system_logs.delete_one({"_id": ObjectId(log_id)})
        return result.deleted_count > 0
    
    async def delete_logs_by_filter(self, level: Optional[str] = None, module: Optional[str] = None, days_old: Optional[int] = None) -> int:
        """根据条件删除日志"""
        query = {}
        
        if level:
            query["level"] = level
        if module:
            query["module"] = module
        if days_old:
            cutoff_date = datetime.utcnow() - timedelta(days=days_old)
            query["timestamp"] = {"$lt": cutoff_date}
        
        result = await self.db.system_logs.delete_many(query)
        return result.deleted_count
    
    async def info(self, module: str, message: str, details: Optional[dict] = None):
        """记录INFO级别日志"""
        log_create = SystemLogCreate(
            level="INFO",
            module=module,
            message=message,
            details=details
        )
        return await self.create_log(log_create)
    
    async def warning(self, module: str, message: str, details: Optional[dict] = None):
        """记录WARNING级别日志"""
        log_create = SystemLogCreate(
            level="WARN",
            module=module,
            message=message,
            details=details
        )
        return await self.create_log(log_create)
    
    async def error(self, module: str, message: str, details: Optional[dict] = None):
        """记录ERROR级别日志"""
        log_create = SystemLogCreate(
            level="ERROR",
            module=module,
            message=message,
            details=details
        )
        return await self.create_log(log_create)
    
    async def get_recent_logs(self, hours: int = 24) -> List[SystemLog]:
        """获取最近几小时的日志"""
        cutoff_date = datetime.utcnow() - timedelta(hours=hours)
        logs_data = await self.db.system_logs.find({"timestamp": {"$gte": cutoff_date}}).to_list(length=None)
        return [SystemLog(**log_data) for log_data in logs_data]
    
    async def get_error_logs(self, days: int = 7) -> List[SystemLog]:
        """获取最近几天的错误日志"""
        cutoff_date = datetime.utcnow() - timedelta(days=days)
        logs_data = await self.db.system_logs.find({
            "level": "ERROR",
            "timestamp": {"$gte": cutoff_date}
        }).to_list(length=None)
        return [SystemLog(**log_data) for log_data in logs_data]
