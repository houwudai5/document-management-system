from fastapi import APIRouter, Depends, HTTPException, Query
from typing import List, Optional
from app.models.log_model import SystemLog, SystemLogCreate
from app.core.database import get_database
from bson import ObjectId
from datetime import datetime, timedelta

router = APIRouter()

@router.get("/", response_model=List[SystemLog])
async def get_logs(
    skip: int = 0,
    limit: int = 100,
    level: Optional[str] = None,
    module: Optional[str] = None,
    db = Depends(get_database)
):
    """获取系统日志列表"""
    query = {}
    
    if level:
        query["level"] = level
    if module:
        query["module"] = module
    
    logs = await db.system_logs.find(query).skip(skip).limit(limit).to_list(length=limit)
    return logs

@router.get("/{log_id}", response_model=SystemLog)
async def get_log(log_id: str, db = Depends(get_database)):
    """根据ID获取系统日志信息"""
    if not ObjectId.is_valid(log_id):
        raise HTTPException(status_code=400, detail="无效的日志ID")
    
    log = await db.system_logs.find_one({"_id": ObjectId(log_id)})
    if not log:
        raise HTTPException(status_code=404, detail="系统日志未找到")
    
    return log

@router.post("/", response_model=SystemLog)
async def create_log(log: SystemLogCreate, db = Depends(get_database)):
    """创建系统日志"""
    log_dict = log.dict()
    log_dict["timestamp"] = datetime.utcnow()
    
    result = await db.system_logs.insert_one(log_dict)
    created_log = await db.system_logs.find_one({"_id": result.inserted_id})
    
    return created_log

@router.delete("/{log_id}")
async def delete_log(log_id: str, db = Depends(get_database)):
    """删除系统日志"""
    if not ObjectId.is_valid(log_id):
        raise HTTPException(status_code=400, detail="无效的日志ID")
    
    result = await db.system_logs.delete_one({"_id": ObjectId(log_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="系统日志未找到")
    
    return {"message": "系统日志删除成功"}

@router.delete("/")
async def delete_logs_by_filter(
    level: Optional[str] = None,
    module: Optional[str] = None,
    days_old: Optional[int] = None,
    db = Depends(get_database)
):
    """根据条件删除系统日志"""
    query = {}
    
    if level:
        query["level"] = level
    if module:
        query["module"] = module
    if days_old:
        cutoff_date = datetime.utcnow().replace(tzinfo=None) - timedelta(days=days_old)
        query["timestamp"] = {"$lt": cutoff_date}
    
    result = await db.system_logs.delete_many(query)
    
    return {"message": f"成功删除 {result.deleted_count} 条系统日志"}
