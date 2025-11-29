from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field
from bson import ObjectId

class PyObjectId(ObjectId):
    """用于Pydantic的ObjectId类型"""
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid objectid")
        return ObjectId(v)

    @classmethod
    def __modify_schema__(cls, field_schema):
        field_schema.update(type="string")

class FileMetadataBase(BaseModel):
    """文件元数据基础模型"""
    file_path: str = Field(..., description="文件完整路径")
    file_name: str = Field(..., description="文件名")
    file_size: int = Field(..., description="文件大小(字节)")
    file_type: str = Field(..., description="文件扩展名")
    mime_type: str = Field(..., description="MIME类型")
    created_at: datetime = Field(..., description="创建时间")
    modified_at: datetime = Field(..., description="修改时间")
    accessed_at: Optional[datetime] = Field(None, description="最后访问时间")
    categories: List[str] = Field(default=[], description="AI分类结果")
    tags: List[str] = Field(default=[], description="用户标签")
    content_preview: Optional[str] = Field(None, description="内容预览")
    is_deleted: bool = Field(default=False, description="软删除标记")
    indexed_at: datetime = Field(default_factory=datetime.utcnow, description="索引时间")

class FileMetadataCreate(FileMetadataBase):
    """创建文件元数据模型"""
    pass

class FileMetadataUpdate(BaseModel):
    """更新文件元数据模型"""
    categories: Optional[List[str]] = None
    tags: Optional[List[str]] = None
    is_deleted: Optional[bool] = None

class FileMetadataInDBBase(FileMetadataBase):
    """数据库中的文件元数据基础模型"""
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")

    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}

class FileMetadata(FileMetadataInDBBase):
    """文件元数据模型"""
    pass

class FileMetadataInDB(FileMetadataInDBBase):
    """数据库中的文件元数据模型"""
    pass
