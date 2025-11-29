from fastapi import APIRouter, Depends, HTTPException, Query
from typing import List, Optional
from app.models.file_model import FileMetadata, FileMetadataCreate, FileMetadataUpdate
from app.core.database import get_database
from bson import ObjectId
from datetime import datetime

router = APIRouter()

@router.get("/", response_model=List[FileMetadata])
async def get_files(
    skip: int = 0,
    limit: int = 100,
    category: Optional[str] = None,
    tag: Optional[str] = None,
    file_type: Optional[str] = None,
    db = Depends(get_database)
):
    """获取文件列表"""
    query = {"is_deleted": False}
    
    if category:
        query["categories"] = category
    if tag:
        query["tags"] = tag
    if file_type:
        query["file_type"] = file_type
    
    files = await db.files.find(query).skip(skip).limit(limit).to_list(length=limit)
    return files

@router.get("/{file_id}", response_model=FileMetadata)
async def get_file(file_id: str, db = Depends(get_database)):
    """根据ID获取文件信息"""
    if not ObjectId.is_valid(file_id):
        raise HTTPException(status_code=400, detail="无效的文件ID")
    
    file = await db.files.find_one({"_id": ObjectId(file_id), "is_deleted": False})
    if not file:
        raise HTTPException(status_code=404, detail="文件未找到")
    
    return file

@router.post("/", response_model=FileMetadata)
async def create_file(file: FileMetadataCreate, db = Depends(get_database)):
    """创建文件记录"""
    file_dict = file.dict()
    file_dict["indexed_at"] = datetime.utcnow()
    
    result = await db.files.insert_one(file_dict)
    created_file = await db.files.find_one({"_id": result.inserted_id})
    
    return created_file

@router.put("/{file_id}", response_model=FileMetadata)
async def update_file(file_id: str, file_update: FileMetadataUpdate, db = Depends(get_database)):
    """更新文件信息"""
    if not ObjectId.is_valid(file_id):
        raise HTTPException(status_code=400, detail="无效的文件ID")
    
    update_data = {k: v for k, v in file_update.dict().items() if v is not None}
    if update_data:
        update_data["indexed_at"] = datetime.utcnow()
        await db.files.update_one(
            {"_id": ObjectId(file_id), "is_deleted": False},
            {"$set": update_data}
        )
    
    updated_file = await db.files.find_one({"_id": ObjectId(file_id)})
    if not updated_file:
        raise HTTPException(status_code=404, detail="文件未找到")
    
    return updated_file

@router.delete("/{file_id}")
async def delete_file(file_id: str, db = Depends(get_database)):
    """删除文件记录（软删除）"""
    if not ObjectId.is_valid(file_id):
        raise HTTPException(status_code=400, detail="无效的文件ID")
    
    result = await db.files.update_one(
        {"_id": ObjectId(file_id)},
        {"$set": {"is_deleted": True, "indexed_at": datetime.utcnow()}}
    )
    
    if result.modified_count == 0:
        raise HTTPException(status_code=404, detail="文件未找到")
    
    return {"message": "文件删除成功"}

@router.post("/{file_id}/tags", response_model=FileMetadata)
async def add_tags(file_id: str, tags: List[str], db = Depends(get_database)):
    """为文件添加标签"""
    if not ObjectId.is_valid(file_id):
        raise HTTPException(status_code=400, detail="无效的文件ID")
    
    await db.files.update_one(
        {"_id": ObjectId(file_id), "is_deleted": False},
        {"$addToSet": {"tags": {"$each": tags}}, "$set": {"indexed_at": datetime.utcnow()}}
    )
    
    updated_file = await db.files.find_one({"_id": ObjectId(file_id)})
    if not updated_file:
        raise HTTPException(status_code=404, detail="文件未找到")
    
    return updated_file

@router.delete("/{file_id}/tags", response_model=FileMetadata)
async def remove_tags(file_id: str, tags: List[str], db = Depends(get_database)):
    """为文件移除标签"""
    if not ObjectId.is_valid(file_id):
        raise HTTPException(status_code=400, detail="无效的文件ID")
    
    await db.files.update_one(
        {"_id": ObjectId(file_id), "is_deleted": False},
        {"$pullAll": {"tags": tags}, "$set": {"indexed_at": datetime.utcnow()}}
    )
    
    updated_file = await db.files.find_one({"_id": ObjectId(file_id)})
    if not updated_file:
        raise HTTPException(status_code=404, detail="文件未找到")
    
    return updated_file
