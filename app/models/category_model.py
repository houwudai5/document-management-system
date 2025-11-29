from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field
from bson import ObjectId
from app.models import PyObjectId

class CategoryBase(BaseModel):
    """分类规则基础模型"""
    category_name: str = Field(..., description="分类名称")
    keywords: List[str] = Field(default=[], description="关键词列表")
    file_types: List[str] = Field(default=[], description="文件类型列表")
    priority: int = Field(default=0, description="优先级")
    is_active: bool = Field(default=True, description="是否启用")

class CategoryCreate(CategoryBase):
    """创建分类规则模型"""
    pass

class CategoryUpdate(BaseModel):
    """更新分类规则模型"""
    category_name: Optional[str] = None
    keywords: Optional[List[str]] = None
    file_types: Optional[List[str]] = None
    priority: Optional[int] = None
    is_active: Optional[bool] = None

class CategoryInDBBase(CategoryBase):
    """数据库中的分类规则基础模型"""
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="创建时间")
    updated_at: datetime = Field(default_factory=datetime.utcnow, description="更新时间")

    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}

class Category(CategoryInDBBase):
    """分类规则模型"""
    pass

class CategoryInDB(CategoryInDBBase):
    """数据库中的分类规则模型"""
    pass
