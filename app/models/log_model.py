from datetime import datetime
from typing import Optional, Dict, Any
from pydantic import BaseModel, Field
from bson import ObjectId
from app.models import PyObjectId

class SystemLogBase(BaseModel):
    """系统日志基础模型"""
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="时间戳")
    level: str = Field(..., description="日志级别(INFO, WARN, ERROR)")
    module: str = Field(..., description="模块名称")
    message: str = Field(..., description="日志消息")

class SystemLogCreate(SystemLogBase):
    """创建系统日志模型"""
    details: Optional[Dict[str, Any]] = None

class SystemLogUpdate(BaseModel):
    """更新系统日志模型"""
    level: Optional[str] = None
    message: Optional[str] = None
    details: Optional[Dict[str, Any]] = None

class SystemLogInDBBase(SystemLogBase):
    """数据库中的系统日志基础模型"""
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    details: Optional[Dict[str, Any]] = None

    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}

class SystemLog(SystemLogInDBBase):
    """系统日志模型"""
    pass

class SystemLogInDB(SystemLogInDBBase):
    """数据库中的系统日志模型"""
    pass
