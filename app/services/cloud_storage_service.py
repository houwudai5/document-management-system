from typing import List, Optional
from app.models.cloud_storage_model import CloudStorageConfig, CloudStorageConfigCreate, CloudStorageConfigUpdate
from app.core.database import get_database
from datetime import datetime

class CloudStorageService:
    """云端存储服务"""
    
    def __init__(self, db):
        self.db = db
    
    async def create_cloud_config(self, config_create: CloudStorageConfigCreate) -> CloudStorageConfig:
        """创建云端存储配置"""
        config_dict = config_create.dict()
        config_dict["created_at"] = datetime.utcnow()
        config_dict["updated_at"] = datetime.utcnow()
        
        result = await self.db.cloud_storage_configs.insert_one(config_dict)
        created_config = await self.db.cloud_storage_configs.find_one({"_id": result.inserted_id})
        
        return CloudStorageConfig(**created_config)
    
    async def get_cloud_config(self, config_id: str) -> Optional[CloudStorageConfig]:
        """根据ID获取云端存储配置"""
        from bson import ObjectId
        
        if not ObjectId.is_valid(config_id):
            return None
            
        config_data = await self.db.cloud_storage_configs.find_one({"_id": ObjectId(config_id)})
        if not config_data:
            return None
            
        return CloudStorageConfig(**config_data)
    
    async def get_user_cloud_configs(self, user_id: str) -> List[CloudStorageConfig]:
        """获取用户的所有云端存储配置"""
        configs_data = await self.db.cloud_storage_configs.find({"user_id": user_id}).to_list(length=None)
        return [CloudStorageConfig(**config_data) for config_data in configs_data]
    
    async def update_cloud_config(self, config_id: str, config_update: CloudStorageConfigUpdate) -> Optional[CloudStorageConfig]:
        """更新云端存储配置"""
        from bson import ObjectId
        
        if not ObjectId.is_valid(config_id):
            return None
            
        update_data = {k: v for k, v in config_update.dict().items() if v is not None}
        if update_data:
            update_data["updated_at"] = datetime.utcnow()
            await self.db.cloud_storage_configs.update_one(
                {"_id": ObjectId(config_id)},
                {"$set": update_data}
            )
        
        updated_config = await self.db.cloud_storage_configs.find_one({"_id": ObjectId(config_id)})
        if not updated_config:
            return None
            
        return CloudStorageConfig(**updated_config)
    
    async def delete_cloud_config(self, config_id: str) -> bool:
        """删除云端存储配置"""
        from bson import ObjectId
        
        if not ObjectId.is_valid(config_id):
            return False
            
        result = await self.db.cloud_storage_configs.delete_one({"_id": ObjectId(config_id)})
        return result.deleted_count > 0
    
    async def get_all_cloud_configs(self, skip: int = 0, limit: int = 100) -> List[CloudStorageConfig]:
        """获取所有云端存储配置"""
        configs_data = await self.db.cloud_storage_configs.find().skip(skip).limit(limit).to_list(length=limit)
        return [CloudStorageConfig(**config_data) for config_data in configs_data]
    
    async def update_token(self, config_id: str, access_token: str, refresh_token: Optional[str] = None, expires_in: Optional[datetime] = None) -> Optional[CloudStorageConfig]:
        """更新访问令牌"""
        from bson import ObjectId
        
        if not ObjectId.is_valid(config_id):
            return None
            
        update_data = {
            "access_token": access_token,
            "updated_at": datetime.utcnow()
        }
        
        if refresh_token is not None:
            update_data["refresh_token"] = refresh_token
            
        if expires_in is not None:
            update_data["expires_in"] = expires_in
        
        await self.db.cloud_storage_configs.update_one(
            {"_id": ObjectId(config_id)},
            {"$set": update_data}
        )
        
        updated_config = await self.db.cloud_storage_configs.find_one({"_id": ObjectId(config_id)})
        if not updated_config:
            return None
            
        return CloudStorageConfig(**updated_config)
    
    async def toggle_active_status(self, config_id: str, is_active: bool) -> Optional[CloudStorageConfig]:
        """切换启用状态"""
        from bson import ObjectId
        
        if not ObjectId.is_valid(config_id):
            return None
            
        await self.db.cloud_storage_configs.update_one(
            {"_id": ObjectId(config_id)},
            {"$set": {"is_active": is_active, "updated_at": datetime.utcnow()}}
        )
        
        updated_config = await self.db.cloud_storage_configs.find_one({"_id": ObjectId(config_id)})
        if not updated_config:
            return None
            
        return CloudStorageConfig(**updated_config)
