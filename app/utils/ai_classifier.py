import asyncio
from typing import List, Dict, Optional
from app.models.file_model import FileMetadata
from app.models.category_model import Category
from app.services.category_service import CategoryService
from app.services.log_service import LogService

class AIFileClassifier:
    """AI文件分类器"""
    
    def __init__(self, category_service: CategoryService, log_service: LogService):
        self.category_service = category_service
        self.log_service = log_service
    
    async def classify_file(self, file_metadata: FileMetadata) -> List[str]:
        """对单个文件进行分类"""
        try:
            categories = await self.category_service.classify_file(file_metadata)
            return categories
        except Exception as e:
            await self.log_service.error("AIFileClassifier", f"分类文件时出错: {file_metadata.file_name}", {"error": str(e)})
            return []
    
    async def classify_files(self, files: List[FileMetadata]) -> Dict[str, List[str]]:
        """对多个文件进行分类"""
        classification_results = {}
        
        for file_metadata in files:
            try:
                categories = await self.classify_file(file_metadata)
                classification_results[file_metadata.id] = categories
            except Exception as e:
                await self.log_service.error("AIFileClassifier", f"分类文件时出错: {file_metadata.file_name}", {"error": str(e)})
                classification_results[file_metadata.id] = []
        
        return classification_results
    
    async def classify_and_update_file(self, file_metadata: FileMetadata) -> Optional[FileMetadata]:
        """分类并更新文件的分类信息"""
        from app.services.file_service import FileService
        
        try:
            # 对文件进行分类
            categories = await self.classify_file(file_metadata)
            
            # 更新文件的分类信息
            # 注意：这里需要获取数据库实例来创建FileService
            # 在实际应用中，可能需要通过依赖注入传递FileService实例
            return None
        except Exception as e:
            await self.log_service.error("AIFileClassifier", f"分类并更新文件时出错: {file_metadata.file_name}", {"error": str(e)})
            return None
    
    async def get_classification_stats(self) -> Dict[str, int]:
        """获取分类统计信息"""
        stats = {}
        
        try:
            # 获取所有分类
            categories = await self.category_service.get_all_categories()
            
            # 统计每个分类的文件数量
            for category in categories:
                files = await self.category_service.get_files_by_category(category.category_name)
                stats[category.category_name] = len(files)
        except Exception as e:
            await self.log_service.error("AIFileClassifier", "获取分类统计信息时出错", {"error": str(e)})
        
        return stats
    
    async def suggest_new_categories(self, files: List[FileMetadata]) -> List[str]:
        """根据文件内容建议新的分类"""
        suggestions = set()
        
        try:
            # 分析文件内容，提取关键词作为分类建议
            for file_metadata in files:
                # 提取文件名中的关键词
                filename_keywords = self._extract_keywords_from_filename(file_metadata.file_name)
                suggestions.update(filename_keywords)
                
                # 如果有内容预览，也提取关键词
                if file_metadata.content_preview:
                    content_keywords = self._extract_keywords_from_content(file_metadata.content_preview)
                    suggestions.update(content_keywords)
        except Exception as e:
            await self.log_service.error("AIFileClassifier", "建议新分类时出错", {"error": str(e)})
        
        return list(suggestions)
    
    def _extract_keywords_from_filename(self, filename: str) -> List[str]:
        """从文件名中提取关键词"""
        # 移除扩展名
        name_without_ext = filename.rsplit('.', 1)[0]
        
        # 简单的关键词提取（实际应用中可以使用更复杂的NLP技术）
        keywords = []
        # 按照常见分隔符分割
        parts = name_without_ext.replace('-', ' ').replace('_', ' ').split()
        
        # 过滤掉太短的词
        keywords = [part for part in parts if len(part) > 2]
        
        return keywords
    
    def _extract_keywords_from_content(self, content: str) -> List[str]:
        """从内容中提取关键词"""
        # 简单的关键词提取（实际应用中可以使用更复杂的NLP技术）
        words = content.split()
        
        # 过滤掉太短的词和常见停用词
        stop_words = {'the', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'is', 'are', 'was', 'were'}
        keywords = [word for word in words if len(word) > 3 and word.lower() not in stop_words]
        
        return keywords[:10]  # 返回前10个关键词
