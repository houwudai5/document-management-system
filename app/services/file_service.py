from typing import List, Optional
from app.models.file_model import FileMetadata, FileMetadataCreate, FileMetadataUpdate
from app.core.database import get_database
from datetime import datetime
import os
import mimetypes

class FileService:
    """文件处理服务"""
    
    def __init__(self, db):
        self.db = db
    
    async def create_file_metadata(self, file_path: str) -> FileMetadata:
        """创建文件元数据"""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"文件不存在: {file_path}")
        
        stat = os.stat(file_path)
        
        # 获取文件信息
        file_name = os.path.basename(file_path)
        file_size = stat.st_size
        file_type = os.path.splitext(file_name)[1].lower()
        mime_type = mimetypes.guess_type(file_path)[0] or "application/octet-stream"
        
        # 创建文件元数据对象
        file_metadata = FileMetadataCreate(
            file_path=file_path,
            file_name=file_name,
            file_size=file_size,
            file_type=file_type,
            mime_type=mime_type,
            created_at=datetime.fromtimestamp(stat.st_ctime),
            modified_at=datetime.fromtimestamp(stat.st_mtime),
            accessed_at=datetime.fromtimestamp(stat.st_atime)
        )
        
        # 保存到数据库
        result = await self.db.files.insert_one(file_metadata.dict())
        created_file = await self.db.files.find_one({"_id": result.inserted_id})
        
        return FileMetadata(**created_file)
    
    async def get_file_by_id(self, file_id: str) -> Optional[FileMetadata]:
        """根据ID获取文件"""
        from bson import ObjectId
        
        if not ObjectId.is_valid(file_id):
            return None
            
        file_data = await self.db.files.find_one({"_id": ObjectId(file_id), "is_deleted": False})
        if not file_data:
            return None
            
        return FileMetadata(**file_data)
    
    async def get_files_by_category(self, category: str) -> List[FileMetadata]:
        """根据分类获取文件列表"""
        files_data = await self.db.files.find({"categories": category, "is_deleted": False}).to_list(length=None)
        return [FileMetadata(**file_data) for file_data in files_data]
    
    async def update_file_categories(self, file_id: str, categories: List[str]) -> Optional[FileMetadata]:
        """更新文件分类"""
        from bson import ObjectId
        
        if not ObjectId.is_valid(file_id):
            return None
            
        await self.db.files.update_one(
            {"_id": ObjectId(file_id), "is_deleted": False},
            {"$set": {"categories": categories, "indexed_at": datetime.utcnow()}}
        )
        
        updated_file = await self.db.files.find_one({"_id": ObjectId(file_id)})
        if not updated_file:
            return None
            
        return FileMetadata(**updated_file)
    
    async def add_file_tags(self, file_id: str, tags: List[str]) -> Optional[FileMetadata]:
        """为文件添加标签"""
        from bson import ObjectId
        
        if not ObjectId.is_valid(file_id):
            return None
            
        await self.db.files.update_one(
            {"_id": ObjectId(file_id), "is_deleted": False},
            {"$addToSet": {"tags": {"$each": tags}}, "$set": {"indexed_at": datetime.utcnow()}}
        )
        
        updated_file = await self.db.files.find_one({"_id": ObjectId(file_id)})
        if not updated_file:
            return None
            
        return FileMetadata(**updated_file)
    
    async def soft_delete_file(self, file_id: str) -> bool:
        """软删除文件"""
        from bson import ObjectId
        
        if not ObjectId.is_valid(file_id):
            return False
            
        result = await self.db.files.update_one(
            {"_id": ObjectId(file_id)},
            {"$set": {"is_deleted": True, "indexed_at": datetime.utcnow()}}
        )
        
        return result.modified_count > 0
