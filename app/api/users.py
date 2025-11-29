from fastapi import APIRouter, Depends, HTTPException
from typing import List
from app.models.user_config_model import UserConfig, UserConfigCreate, UserConfigUpdate
from app.core.database import get_database
from bson import ObjectId
from datetime import datetime

router = APIRouter()

@router.get("/", response_model=List[UserConfig])
async def get_users(skip: int = 0, limit: int = 100, db = Depends(get_database)):
    """获取用户配置列表"""
    users = await db.user_configs.find().skip(skip).limit(limit).to_list(length=limit)
    return users

@router.get("/{user_id}", response_model=UserConfig)
async def get_user(user_id: str, db = Depends(get_database)):
    """根据ID获取用户配置信息"""
    user = await db.user_configs.find_one({"user_id": user_id})
    if not user:
        raise HTTPException(status_code=404, detail="用户配置未找到")
    
    return user

@router.post("/", response_model=UserConfig)
async def create_user(user: UserConfigCreate, db = Depends(get_database)):
    """创建用户配置"""
    # 检查用户是否已存在
    existing_user = await db.user_configs.find_one({"user_id": user.user_id})
    if existing_user:
        raise HTTPException(status_code=400, detail="用户配置已存在")
    
    user_dict = user.dict()
    user_dict["created_at"] = datetime.utcnow()
    user_dict["updated_at"] = datetime.utcnow()
    
    result = await db.user_configs.insert_one(user_dict)
    created_user = await db.user_configs.find_one({"_id": result.inserted_id})
    
    return created_user

@router.put("/{user_id}", response_model=UserConfig)
async def update_user(user_id: str, user_update: UserConfigUpdate, db = Depends(get_database)):
    """更新用户配置信息"""
    update_data = {k: v for k, v in user_update.dict().items() if v is not None}
    if update_data:
        update_data["updated_at"] = datetime.utcnow()
        await db.user_configs.update_one(
            {"user_id": user_id},
            {"$set": update_data}
        )
    
    updated_user = await db.user_configs.find_one({"user_id": user_id})
    if not updated_user:
        raise HTTPException(status_code=404, detail="用户配置未找到")
    
    return updated_user

@router.delete("/{user_id}")
async def delete_user(user_id: str, db = Depends(get_database)):
    """删除用户配置"""
    result = await db.user_configs.delete_one({"user_id": user_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="用户配置未找到")
    
    return {"message": "用户配置删除成功"}
