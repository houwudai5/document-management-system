import os
import asyncio
from typing import List, Callable, Optional
from pathlib import Path
from app.models.file_model import FileMetadata
from app.services.file_service import FileService
from app.services.log_service import LogService

class FileScanner:
    """文件扫描器"""
    
    def __init__(self, file_service: FileService, log_service: LogService):
        self.file_service = file_service
        self.log_service = log_service
    
    async def scan_directory(self, directory_path: str, ignore_patterns: Optional[List[str]] = None) -> List[FileMetadata]:
        """扫描目录中的所有文件"""
        if ignore_patterns is None:
            ignore_patterns = []
        
        scanned_files = []
        
        try:
            # 检查目录是否存在
            if not os.path.exists(directory_path):
                await self.log_service.warning("FileScanner", f"目录不存在: {directory_path}")
                return scanned_files
            
            # 遍历目录
            for root, dirs, files in os.walk(directory_path):
                # 检查是否应该忽略此目录
                if self._should_ignore_path(root, ignore_patterns):
                    continue
                
                # 处理文件
                for file_name in files:
                    file_path = os.path.join(root, file_name)
                    
                    # 检查是否应该忽略此文件
                    if self._should_ignore_file(file_path, ignore_patterns):
                        continue
                    
                    try:
                        # 创建文件元数据
                        file_metadata = await self.file_service.create_file_metadata(file_path)
                        scanned_files.append(file_metadata)
                    except Exception as e:
                        await self.log_service.error("FileScanner", f"处理文件时出错: {file_path}", {"error": str(e)})
        
        except Exception as e:
            await self.log_service.error("FileScanner", f"扫描目录时出错: {directory_path}", {"error": str(e)})
        
        return scanned_files
    
    def _should_ignore_path(self, path: str, ignore_patterns: List[str]) -> bool:
        """检查是否应该忽略路径"""
        path_obj = Path(path)
        
        for pattern in ignore_patterns:
            # 检查目录名是否匹配忽略模式
            if pattern in path_obj.name:
                return True
            
            # 检查完整路径是否匹配忽略模式
            if pattern in str(path_obj):
                return True
        
        return False
    
    def _should_ignore_file(self, file_path: str, ignore_patterns: List[str]) -> bool:
        """检查是否应该忽略文件"""
        file_name = os.path.basename(file_path)
        
        for pattern in ignore_patterns:
            # 检查文件名是否匹配忽略模式
            if pattern == file_name:
                return True
            
            # 检查扩展名是否匹配忽略模式
            if file_name.endswith(pattern):
                return True
            
            # 检查完整路径是否匹配忽略模式
            if pattern in file_path:
                return True
        
        return False
    
    async def scan_directories(self, directories: List[str], ignore_patterns: Optional[List[str]] = None) -> List[FileMetadata]:
        """扫描多个目录"""
        all_files = []
        
        for directory in directories:
            files = await self.scan_directory(directory, ignore_patterns)
            all_files.extend(files)
        
        return all_files
    
    async def get_new_files(self, directory_path: str, since_time: float, ignore_patterns: Optional[List[str]] = None) -> List[FileMetadata]:
        """获取自指定时间以来的新文件"""
        if ignore_patterns is None:
            ignore_patterns = []
        
        new_files = []
        
        try:
            if not os.path.exists(directory_path):
                await self.log_service.warning("FileScanner", f"目录不存在: {directory_path}")
                return new_files
            
            for root, dirs, files in os.walk(directory_path):
                if self._should_ignore_path(root, ignore_patterns):
                    continue
                
                for file_name in files:
                    file_path = os.path.join(root, file_name)
                    
                    if self._should_ignore_file(file_path, ignore_patterns):
                        continue
                    
                    try:
                        # 检查文件修改时间
                        stat = os.stat(file_path)
                        if stat.st_mtime > since_time:
                            file_metadata = await self.file_service.create_file_metadata(file_path)
                            new_files.append(file_metadata)
                    except Exception as e:
                        await self.log_service.error("FileScanner", f"检查文件时间时出错: {file_path}", {"error": str(e)})
        
        except Exception as e:
            await self.log_service.error("FileScanner", f"扫描新文件时出错: {directory_path}", {"error": str(e)})
        
        return new_files
