from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field
from bson import ObjectId
from app.models import PyObjectId

class NotificationSettings(BaseModel):
    """通知设置"""
    email: Optional[str] = None
    enabled: bool = True

class UserConfigBase(BaseModel):
    """用户配置基础模型"""
    user_id: str = Field(..., description="用户ID")
    watch_directories: List[str] = Field(default=[], description="监控目录列表")
    ignored_patterns: List[str] = Field(default=[], description="忽略模式")
    scan_interval: int = Field(default=30, description="扫描间隔(分钟)")
    auto_classify: bool = Field(default=True, description="是否自动分类")

class UserConfigCreate(UserConfigBase):
    """创建用户配置模型"""
    notification_settings: NotificationSettings = Field(default_factory=NotificationSettings)

class UserConfigUpdate(BaseModel):
    """更新用户配置模型"""
    watch_directories: Optional[List[str]] = None
    ignored_patterns: Optional[List[str]] = None
    scan_interval: Optional[int] = None
    auto_classify: Optional[bool] = None
    notification_settings: Optional[NotificationSettings] = None

class UserConfigInDBBase(UserConfigBase):
    """数据库中的用户配置基础模型"""
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    notification_settings: NotificationSettings = Field(default_factory=NotificationSettings)
    created_at: datetime = Field(default_factory=datetime.utcnow, description="创建时间")
    updated_at: datetime = Field(default_factory=datetime.utcnow, description="更新时间")

    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}

class UserConfig(UserConfigInDBBase):
    """用户配置模型"""
    pass

class UserConfigInDB(UserConfigInDBBase):
    """数据库中的用户配置模型"""
    pass
