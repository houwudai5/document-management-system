from typing import List, Optional
from app.models.category_model import Category, CategoryCreate, CategoryUpdate
from app.models.file_model import FileMetadata
from app.core.database import get_database
from datetime import datetime
import re

class CategoryService:
    """分类服务"""
    
    def __init__(self, db):
        self.db = db
    
    async def create_category(self, category_create: CategoryCreate) -> Category:
        """创建分类规则"""
        category_dict = category_create.dict()
        category_dict["created_at"] = datetime.utcnow()
        category_dict["updated_at"] = datetime.utcnow()
        
        result = await self.db.categories.insert_one(category_dict)
        created_category = await self.db.categories.find_one({"_id": result.inserted_id})
        
        return Category(**created_category)
    
    async def get_all_categories(self, skip: int = 0, limit: int = 100) -> List[Category]:
        """获取所有分类规则"""
        categories_data = await self.db.categories.find().skip(skip).limit(limit).to_list(length=limit)
        return [Category(**category_data) for category_data in categories_data]
    
    async def get_category_by_id(self, category_id: str) -> Optional[Category]:
        """根据ID获取分类规则"""
        from bson import ObjectId
        
        if not ObjectId.is_valid(category_id):
            return None
            
        category_data = await self.db.categories.find_one({"_id": ObjectId(category_id)})
        if not category_data:
            return None
            
        return Category(**category_data)
    
    async def update_category(self, category_id: str, category_update: CategoryUpdate) -> Optional[Category]:
        """更新分类规则"""
        from bson import ObjectId
        
        if not ObjectId.is_valid(category_id):
            return None
            
        update_data = {k: v for k, v in category_update.dict().items() if v is not None}
        if update_data:
            update_data["updated_at"] = datetime.utcnow()
            await self.db.categories.update_one(
                {"_id": ObjectId(category_id)},
                {"$set": update_data}
            )
        
        updated_category = await self.db.categories.find_one({"_id": ObjectId(category_id)})
        if not updated_category:
            return None
            
        return Category(**updated_category)
    
    async def delete_category(self, category_id: str) -> bool:
        """删除分类规则"""
        from bson import ObjectId
        
        if not ObjectId.is_valid(category_id):
            return False
            
        result = await self.db.categories.delete_one({"_id": ObjectId(category_id)})
        return result.deleted_count > 0
    
    async def classify_file(self, file_metadata: FileMetadata) -> List[str]:
        """根据文件元数据进行分类"""
        categories = []
        
        # 获取所有启用的分类规则
        categories_data = await self.db.categories.find({"is_active": True}).to_list(length=None)
        active_categories = [Category(**category_data) for category_data in categories_data]
        
        # 根据优先级排序
        active_categories.sort(key=lambda x: x.priority, reverse=True)
        
        # 应用分类规则
        for category in active_categories:
            if self._matches_category_rules(category, file_metadata):
                categories.append(category.category_name)
        
        return categories
    
    def _matches_category_rules(self, category: Category, file_metadata: FileMetadata) -> bool:
        """检查文件是否匹配分类规则"""
        # 检查文件类型
        if category.file_types and file_metadata.file_type not in category.file_types:
            return False
        
        # 检查关键词
        if category.keywords:
            content = (file_metadata.file_name + " " + (file_metadata.content_preview or "")).lower()
            for keyword in category.keywords:
                if re.search(r'\b' + re.escape(keyword.lower()) + r'\b', content):
                    return True
            return False
        
        # 如果没有关键词要求，则根据文件类型匹配
        return True
    
    async def get_files_by_category(self, category_name: str) -> List[FileMetadata]:
        """获取指定分类的文件"""
        files_data = await self.db.files.find({"categories": category_name, "is_deleted": False}).to_list(length=None)
        return [FileMetadata(**file_data) for file_data in files_data]
