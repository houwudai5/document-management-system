from typing import List, Optional
from app.models.user_config_model import UserConfig, UserConfigCreate, UserConfigUpdate
from app.core.database import get_database
from datetime import datetime

class UserService:
    """用户配置服务"""
    
    def __init__(self, db):
        self.db = db
    
    async def create_user_config(self, user_create: UserConfigCreate) -> UserConfig:
        """创建用户配置"""
        # 检查用户是否已存在
        existing_user = await self.db.user_configs.find_one({"user_id": user_create.user_id})
        if existing_user:
            raise ValueError(f"用户配置已存在: {user_create.user_id}")
        
        user_dict = user_create.dict()
        user_dict["created_at"] = datetime.utcnow()
        user_dict["updated_at"] = datetime.utcnow()
        
        result = await self.db.user_configs.insert_one(user_dict)
        created_user = await self.db.user_configs.find_one({"_id": result.inserted_id})
        
        return UserConfig(**created_user)
    
    async def get_user_config(self, user_id: str) -> Optional[UserConfig]:
        """获取用户配置"""
        user_data = await self.db.user_configs.find_one({"user_id": user_id})
        if not user_data:
            return None
            
        return UserConfig(**user_data)
    
    async def update_user_config(self, user_id: str, user_update: UserConfigUpdate) -> Optional[UserConfig]:
        """更新用户配置"""
        update_data = {k: v for k, v in user_update.dict().items() if v is not None}
        if update_data:
            update_data["updated_at"] = datetime.utcnow()
            await self.db.user_configs.update_one(
                {"user_id": user_id},
                {"$set": update_data}
            )
        
        updated_user = await self.db.user_configs.find_one({"user_id": user_id})
        if not updated_user:
            return None
            
        return UserConfig(**updated_user)
    
    async def delete_user_config(self, user_id: str) -> bool:
        """删除用户配置"""
        result = await self.db.user_configs.delete_one({"user_id": user_id})
        return result.deleted_count > 0
    
    async def get_all_user_configs(self, skip: int = 0, limit: int = 100) -> List[UserConfig]:
        """获取所有用户配置"""
        users_data = await self.db.user_configs.find().skip(skip).limit(limit).to_list(length=limit)
        return [UserConfig(**user_data) for user_data in users_data]
    
    async def add_watch_directory(self, user_id: str, directory: str) -> Optional[UserConfig]:
        """添加监控目录"""
        user_config = await self.get_user_config(user_id)
        if not user_config:
            return None
        
        if directory not in user_config.watch_directories:
            await self.db.user_configs.update_one(
                {"user_id": user_id},
                {"$push": {"watch_directories": directory}, "$set": {"updated_at": datetime.utcnow()}}
            )
        
        return await self.get_user_config(user_id)
    
    async def remove_watch_directory(self, user_id: str, directory: str) -> Optional[UserConfig]:
        """移除监控目录"""
        user_config = await self.get_user_config(user_id)
        if not user_config:
            return None
        
        if directory in user_config.watch_directories:
            await self.db.user_configs.update_one(
                {"user_id": user_id},
                {"$pull": {"watch_directories": directory}, "$set": {"updated_at": datetime.utcnow()}}
            )
        
        return await self.get_user_config(user_id)
