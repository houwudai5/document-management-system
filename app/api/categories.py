from fastapi import APIRouter, Depends, HTTPException
from typing import List
from app.models.category_model import Category, CategoryCreate, CategoryUpdate
from app.core.database import get_database
from bson import ObjectId
from datetime import datetime

router = APIRouter()

@router.get("/", response_model=List[Category])
async def get_categories(skip: int = 0, limit: int = 100, db = Depends(get_database)):
    """获取分类列表"""
    categories = await db.categories.find().skip(skip).limit(limit).to_list(length=limit)
    return categories

@router.get("/{category_id}", response_model=Category)
async def get_category(category_id: str, db = Depends(get_database)):
    """根据ID获取分类信息"""
    if not ObjectId.is_valid(category_id):
        raise HTTPException(status_code=400, detail="无效的分类ID")
    
    category = await db.categories.find_one({"_id": ObjectId(category_id)})
    if not category:
        raise HTTPException(status_code=404, detail="分类未找到")
    
    return category

@router.post("/", response_model=Category)
async def create_category(category: CategoryCreate, db = Depends(get_database)):
    """创建分类"""
    category_dict = category.dict()
    category_dict["created_at"] = datetime.utcnow()
    category_dict["updated_at"] = datetime.utcnow()
    
    result = await db.categories.insert_one(category_dict)
    created_category = await db.categories.find_one({"_id": result.inserted_id})
    
    return created_category

@router.put("/{category_id}", response_model=Category)
async def update_category(category_id: str, category_update: CategoryUpdate, db = Depends(get_database)):
    """更新分类信息"""
    if not ObjectId.is_valid(category_id):
        raise HTTPException(status_code=400, detail="无效的分类ID")
    
    update_data = {k: v for k, v in category_update.dict().items() if v is not None}
    if update_data:
        update_data["updated_at"] = datetime.utcnow()
        await db.categories.update_one(
            {"_id": ObjectId(category_id)},
            {"$set": update_data}
        )
    
    updated_category = await db.categories.find_one({"_id": ObjectId(category_id)})
    if not updated_category:
        raise HTTPException(status_code=404, detail="分类未找到")
    
    return updated_category

@router.delete("/{category_id}")
async def delete_category(category_id: str, db = Depends(get_database)):
    """删除分类"""
    if not ObjectId.is_valid(category_id):
        raise HTTPException(status_code=400, detail="无效的分类ID")
    
    result = await db.categories.delete_one({"_id": ObjectId(category_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="分类未找到")
    
    return {"message": "分类删除成功"}
