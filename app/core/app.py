import asyncio
import os
from typing import List, Optional
from datetime import datetime

from app.core.config import settings
from app.core.database import get_database, init_db
from app.models.file_model import FileMetadata
from app.models.category_model import Category
from app.models.user_config_model import UserConfig
from app.models.cloud_storage_model import CloudStorageConfig

from app.services.file_service import FileService
from app.services.category_service import CategoryService
from app.services.user_service import UserService
from app.services.cloud_storage_service import CloudStorageService
from app.services.log_service import LogService

from app.utils.file_scanner import FileScanner
from app.utils.ai_classifier import AIFileClassifier
from app.utils.cloud_storage import CloudStorageManager
from app.utils.task_manager import TaskManager

class SmartFileManagerApp:
    """智能文件管理器主应用类"""
    
    def __init__(self):
        self.db = None
        self.file_service = None
        self.category_service = None
        self.user_service = None
        self.cloud_storage_service = None
        self.log_service = None
        
        self.file_scanner = None
        self.ai_classifier = None
        self.cloud_storage_manager = None
        self.task_manager = None
        
        self.initialized = False
    
    async def initialize(self):
        """初始化应用"""
        if self.initialized:
            return
        
        try:
            # 初始化数据库
            self.db = await get_database()
            await init_db(self.db)
            
            # 初始化服务
            self.file_service = FileService(self.db)
            self.category_service = CategoryService(self.db)
            self.user_service = UserService(self.db)
            self.cloud_storage_service = CloudStorageService(self.db)
            self.log_service = LogService(self.db)
            
            # 初始化工具
            self.file_scanner = FileScanner(self.file_service, self.log_service)
            self.ai_classifier = AIFileClassifier(self.category_service, self.log_service)
            self.cloud_storage_manager = CloudStorageManager(self.log_service)
            self.task_manager = TaskManager(self.log_service)
            
            # 启动任务管理器
            self.task_manager.start()
            
            # 初始化默认分类规则
            await self._init_default_categories()
            
            self.initialized = True
            await self.log_service.info("SmartFileManagerApp", "应用初始化完成")
            
        except Exception as e:
            if self.log_service:
                await self.log_service.error("SmartFileManagerApp", "应用初始化失败", {"error": str(e)})
            raise
    
    async def _init_default_categories(self):
        """初始化默认分类规则"""
        try:
            # 检查是否已有分类规则
            existing_categories = await self.category_service.get_all_categories()
            if existing_categories:
                return
            
            # 创建默认分类规则
            default_categories = [
                {
                    "category_name": "文档",
                    "description": "文档文件",
                    "file_types": [".doc", ".docx", ".pdf", ".txt", ".md", ".rtf"],
                    "keywords": ["document", "文档", "report", "报告"],
                    "priority": 10,
                    "is_active": True
                },
                {
                    "category_name": "图片",
                    "description": "图像文件",
                    "file_types": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".svg"],
                    "keywords": ["image", "photo", "图片", "照片"],
                    "priority": 9,
                    "is_active": True
                },
                {
                    "category_name": "视频",
                    "description": "视频文件",
                    "file_types": [".mp4", ".avi", ".mov", ".wmv", ".flv", ".mkv"],
                    "keywords": ["video", "movie", "影片", "视频"],
                    "priority": 8,
                    "is_active": True
                },
                {
                    "category_name": "音频",
                    "description": "音频文件",
                    "file_types": [".mp3", ".wav", ".flac", ".aac", ".ogg"],
                    "keywords": ["audio", "music", "音乐", "音频"],
                    "priority": 7,
                    "is_active": True
                },
                {
                    "category_name": "代码",
                    "description": "代码文件",
                    "file_types": [".py", ".js", ".java", ".cpp", ".html", ".css", ".php", ".rb", ".go"],
                    "keywords": ["code", "program", "代码", "程序"],
                    "priority": 6,
                    "is_active": True
                },
                {
                    "category_name": "压缩包",
                    "description": "压缩文件",
                    "file_types": [".zip", ".rar", ".7z", ".tar", ".gz"],
                    "keywords": ["archive", "compressed", "压缩"],
                    "priority": 5,
                    "is_active": True
                }
            ]
            
            for category_data in default_categories:
                from app.models.category_model import CategoryCreate
                category_create = CategoryCreate(**category_data)
                await self.category_service.create_category(category_create)
            
            await self.log_service.info("SmartFileManagerApp", "默认分类规则初始化完成")
            
        except Exception as e:
            await self.log_service.error("SmartFileManagerApp", "初始化默认分类规则失败", {"error": str(e)})
    
    async def scan_and_classify_directory(self, directory_path: str, user_id: str = "default") -> List[FileMetadata]:
        """扫描目录并自动分类文件"""
        if not self.initialized:
            await self.initialize()
        
        try:
            # 记录开始日志
            await self.log_service.info("SmartFileManagerApp", "开始扫描目录", {
                "directory": directory_path,
                "user_id": user_id
            })
            
            # 获取用户配置
            user_config = await self.user_service.get_user_config(user_id)
            ignore_patterns = []
            if user_config and user_config.ignore_patterns:
                ignore_patterns = user_config.ignore_patterns
            
            # 扫描目录
            scanned_files = await self.file_scanner.scan_directory(directory_path, ignore_patterns)
            await self.log_service.info("SmartFileManagerApp", "目录扫描完成", {
                "directory": directory_path,
                "file_count": len(scanned_files)
            })
            
            # 对文件进行分类
            classification_results = await self.ai_classifier.classify_files(scanned_files)
            
            # 更新文件分类信息
            classified_files = []
            for file_metadata in scanned_files:
                categories = classification_results.get(file_metadata.id, [])
                if categories:
                    updated_file = await self.file_service.update_file_categories(file_metadata.id, categories)
                    if updated_file:
                        classified_files.append(updated_file)
                else:
                    classified_files.append(file_metadata)
            
            await self.log_service.info("SmartFileManagerApp", "文件分类完成", {
                "classified_count": len(classified_files)
            })
            
            return classified_files
            
        except Exception as e:
            await self.log_service.error("SmartFileManagerApp", "扫描和分类目录时出错", {
                "directory": directory_path,
                "error": str(e)
            })
            raise
    
    async def sync_files_to_cloud(self, user_id: str = "default"):
        """同步文件到云端"""
        if not self.initialized:
            await self.initialize()
        
        try:
            # 获取用户的云端存储配置
            cloud_configs = await self.cloud_storage_service.get_user_cloud_configs(user_id)
            active_configs = [config for config in cloud_configs if config.is_active]
            
            if not active_configs:
                await self.log_service.info("SmartFileManagerApp", "没有启用的云端存储配置", {"user_id": user_id})
                return
            
            # 获取所有未删除的文件
            from bson import ObjectId
            files_cursor = self.db.files.find({"is_deleted": False})
            files_data = await files_cursor.to_list(length=None)
            files = [FileMetadata(**file_data) for file_data in files_data]
            
            # 同步文件到每个启用的云端存储
            for config in active_configs:
                try:
                    results = await self.cloud_storage_manager.sync_files_to_cloud(files, config)
                    success_count = sum(1 for success in results.values() if success)
                    await self.log_service.info("SmartFileManagerApp", "云端同步完成", {
                        "provider": config.provider,
                        "total_files": len(files),
                        "success_count": success_count
                    })
                except Exception as e:
                    await self.log_service.error("SmartFileManagerApp", "云端同步出错", {
                        "provider": config.provider,
                        "error": str(e)
                    })
            
        except Exception as e:
            await self.log_service.error("SmartFileManagerApp", "同步文件到云端时出错", {
                "user_id": user_id,
                "error": str(e)
            })
            raise
    
    async def start_background_tasks(self):
        """启动后台任务"""
        if not self.initialized:
            await self.initialize()
        
        try:
            # 调度定期扫描任务（每小时执行一次）
            self.task_manager.schedule_task(
                "hourly_scan",
                self._hourly_scan_task(),
                interval=3600,  # 1小时
                delay=3600      # 1小时后开始
            )
            
            # 调度定期云端同步任务（每天执行一次）
            self.task_manager.schedule_task(
                "daily_sync",
                self._daily_sync_task(),
                interval=86400,  # 24小时
                delay=86400      # 24小时后开始
            )
            
            await self.log_service.info("SmartFileManagerApp", "后台任务已启动")
            
        except Exception as e:
            await self.log_service.error("SmartFileManagerApp", "启动后台任务时出错", {"error": str(e)})
            raise
    
    async def _hourly_scan_task(self):
        """每小时扫描任务"""
        try:
            # 获取所有用户配置
            user_configs = await self.user_service.get_all_user_configs()
            
            for user_config in user_configs:
                # 扫描用户的监控目录
                for directory in user_config.watch_directories:
                    if os.path.exists(directory):
                        await self.scan_and_classify_directory(directory, user_config.user_id)
            
            await self.log_service.info("SmartFileManagerApp", "每小时扫描任务完成")
            
        except Exception as e:
            await self.log_service.error("SmartFileManagerApp", "每小时扫描任务出错", {"error": str(e)})
    
    async def _daily_sync_task(self):
        """每日同步任务"""
        try:
            # 同步所有用户的文件到云端
            user_configs = await self.user_service.get_all_user_configs()
            
            for user_config in user_configs:
                await self.sync_files_to_cloud(user_config.user_id)
            
            await self.log_service.info("SmartFileManagerApp", "每日同步任务完成")
            
        except Exception as e:
            await self.log_service.error("SmartFileManagerApp", "每日同步任务出错", {"error": str(e)})
    
    async def shutdown(self):
        """关闭应用"""
        try:
            if self.task_manager:
                self.task_manager.stop()
            
            await self.log_service.info("SmartFileManagerApp", "应用已关闭")
            
        except Exception as e:
            if self.log_service:
                await self.log_service.error("SmartFileManagerApp", "关闭应用时出错", {"error": str(e)})
