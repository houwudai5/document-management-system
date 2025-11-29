from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field
from bson import ObjectId
from app.models import PyObjectId

class SyncSettings(BaseModel):
    """同步设置"""
    auto_sync: bool = True
    sync_interval: int = 30  # 同步间隔(分钟)
    file_types: List[str] = Field(default=[], description="同步的文件类型")

class CloudStorageConfigBase(BaseModel):
    """云端存储配置基础模型"""
    user_id: str = Field(..., description="用户ID")
    provider: str = Field(..., description="云存储提供商(如: aliyun, baidu, onedrive, google)")
    access_token: str = Field(..., description="访问令牌")
    refresh_token: Optional[str] = Field(None, description="刷新令牌")
    expires_in: Optional[datetime] = Field(None, description="令牌过期时间")
    root_folder_id: Optional[str] = Field(None, description="根文件夹ID")
    is_active: bool = Field(default=True, description="是否启用")

class CloudStorageConfigCreate(CloudStorageConfigBase):
    """创建云端存储配置模型"""
    sync_settings: SyncSettings = Field(default_factory=SyncSettings)

class CloudStorageConfigUpdate(BaseModel):
    """更新云端存储配置模型"""
    access_token: Optional[str] = None
    refresh_token: Optional[str] = None
    expires_in: Optional[datetime] = None
    root_folder_id: Optional[str] = None
    is_active: Optional[bool] = None
    sync_settings: Optional[SyncSettings] = None

class CloudStorageConfigInDBBase(CloudStorageConfigBase):
    """数据库中的云端存储配置基础模型"""
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    sync_settings: SyncSettings = Field(default_factory=SyncSettings)
    created_at: datetime = Field(default_factory=datetime.utcnow, description="创建时间")
    updated_at: datetime = Field(default_factory=datetime.utcnow, description="更新时间")

    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}

class CloudStorageConfig(CloudStorageConfigInDBBase):
    """云端存储配置模型"""
    pass

class CloudStorageConfigInDB(CloudStorageConfigInDBBase):
    """数据库中的云端存储配置模型"""
    pass
