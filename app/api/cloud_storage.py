from fastapi import APIRouter, Depends, HTTPException
from typing import List
from app.models.cloud_storage_model import CloudStorageConfig, CloudStorageConfigCreate, CloudStorageConfigUpdate
from app.core.database import get_database
from bson import ObjectId
from datetime import datetime

router = APIRouter()

@router.get("/", response_model=List[CloudStorageConfig])
async def get_cloud_configs(skip: int = 0, limit: int = 100, db = Depends(get_database)):
    """获取云端存储配置列表"""
    configs = await db.cloud_storage_configs.find().skip(skip).limit(limit).to_list(length=limit)
    return configs

@router.get("/{config_id}", response_model=CloudStorageConfig)
async def get_cloud_config(config_id: str, db = Depends(get_database)):
    """根据ID获取云端存储配置信息"""
    if not ObjectId.is_valid(config_id):
        raise HTTPException(status_code=400, detail="无效的配置ID")
    
    config = await db.cloud_storage_configs.find_one({"_id": ObjectId(config_id)})
    if not config:
        raise HTTPException(status_code=404, detail="云端存储配置未找到")
    
    return config

@router.post("/", response_model=CloudStorageConfig)
async def create_cloud_config(config: CloudStorageConfigCreate, db = Depends(get_database)):
    """创建云端存储配置"""
    config_dict = config.dict()
    config_dict["created_at"] = datetime.utcnow()
    config_dict["updated_at"] = datetime.utcnow()
    
    result = await db.cloud_storage_configs.insert_one(config_dict)
    created_config = await db.cloud_storage_configs.find_one({"_id": result.inserted_id})
    
    return created_config

@router.put("/{config_id}", response_model=CloudStorageConfig)
async def update_cloud_config(config_id: str, config_update: CloudStorageConfigUpdate, db = Depends(get_database)):
    """更新云端存储配置信息"""
    if not ObjectId.is_valid(config_id):
        raise HTTPException(status_code=400, detail="无效的配置ID")
    
    update_data = {k: v for k, v in config_update.dict().items() if v is not None}
    if update_data:
        update_data["updated_at"] = datetime.utcnow()
        await db.cloud_storage_configs.update_one(
            {"_id": ObjectId(config_id)},
            {"$set": update_data}
        )
    
    updated_config = await db.cloud_storage_configs.find_one({"_id": ObjectId(config_id)})
    if not updated_config:
        raise HTTPException(status_code=404, detail="云端存储配置未找到")
    
    return updated_config

@router.delete("/{config_id}")
async def delete_cloud_config(config_id: str, db = Depends(get_database)):
    """删除云端存储配置"""
    if not ObjectId.is_valid(config_id):
        raise HTTPException(status_code=400, detail="无效的配置ID")
    
    result = await db.cloud_storage_configs.delete_one({"_id": ObjectId(config_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="云端存储配置未找到")
    
    return {"message": "云端存储配置删除成功"}
