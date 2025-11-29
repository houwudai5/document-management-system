import argparse
import asyncio
import os
import sys
from typing import List, Optional

from app.core.app import SmartFileManagerApp
from app.core.config import settings
from app.models.user_config_model import UserConfigCreate
from app.models.cloud_storage_model import CloudStorageConfigCreate

class SmartFileManagerCLI:
    """智能文件管理器命令行界面"""
    
    def __init__(self):
        self.app = SmartFileManagerApp()
        self.parser = self._create_parser()
    
    def _create_parser(self) -> argparse.ArgumentParser:
        """创建命令行参数解析器"""
        parser = argparse.ArgumentParser(
            prog='smart-fm',
            description='智能文件管理系统',
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
使用示例:
  smart-fm init                           # 初始化系统
  smart-fm scan /path/to/directory        # 扫描并分类目录
  smart-fm config user --add-dir /path    # 添加监控目录
  smart-fm sync                           # 同步文件到云端
  smart-fm status                         # 查看系统状态
            """
        )
        
        subparsers = parser.add_subparsers(dest='command', help='可用命令')
        
        # 初始化命令
        init_parser = subparsers.add_parser('init', help='初始化系统')
        
        # 扫描命令
        scan_parser = subparsers.add_parser('scan', help='扫描并分类目录')
        scan_parser.add_argument('directory', help='要扫描的目录路径')
        scan_parser.add_argument('--user', default='default', help='用户ID')
        
        # 配置命令
        config_parser = subparsers.add_parser('config', help='配置管理')
        config_subparsers = config_parser.add_subparsers(dest='config_command')
        
        # 用户配置
        user_config_parser = config_subparsers.add_parser('user', help='用户配置')
        user_config_parser.add_argument('--add-dir', help='添加监控目录')
        user_config_parser.add_argument('--remove-dir', help='移除监控目录')
        user_config_parser.add_argument('--set-ignore', help='设置忽略模式')
        user_config_parser.add_argument('--user', default='default', help='用户ID')
        
        # 云端存储配置
        cloud_config_parser = config_subparsers.add_parser('cloud', help='云端存储配置')
        cloud_config_parser.add_argument('--add', help='添加云端存储配置')
        cloud_config_parser.add_argument('--remove', help='移除云端存储配置')
        cloud_config_parser.add_argument('--enable', help='启用云端存储配置')
        cloud_config_parser.add_argument('--disable', help='禁用云端存储配置')
        cloud_config_parser.add_argument('--user', default='default', help='用户ID')
        
        # 同步命令
        sync_parser = subparsers.add_parser('sync', help='同步文件到云端')
        sync_parser.add_argument('--user', default='default', help='用户ID')
        
        # 状态命令
        status_parser = subparsers.add_parser('status', help='查看系统状态')
        
        # 列表命令
        list_parser = subparsers.add_parser('list', help='列出文件或分类')
        list_parser.add_argument('type', choices=['files', 'categories'], help='要列出的类型')
        list_parser.add_argument('--category', help='按分类筛选文件')
        list_parser.add_argument('--user', default='default', help='用户ID')
        
        return parser
    
    async def run(self, args: List[str] = None):
        """运行命令行界面"""
        try:
            parsed_args = self.parser.parse_args(args)
            
            if not parsed_args.command:
                self.parser.print_help()
                return
            
            await self.app.initialize()
            
            if parsed_args.command == 'init':
                await self._handle_init()
            elif parsed_args.command == 'scan':
                await self._handle_scan(parsed_args)
            elif parsed_args.command == 'config':
                await self._handle_config(parsed_args)
            elif parsed_args.command == 'sync':
                await self._handle_sync(parsed_args)
            elif parsed_args.command == 'status':
                await self._handle_status()
            elif parsed_args.command == 'list':
                await self._handle_list(parsed_args)
            else:
                print(f"未知命令: {parsed_args.command}")
                self.parser.print_help()
                
        except Exception as e:
            print(f"错误: {e}")
            sys.exit(1)
        finally:
            await self.app.shutdown()
    
    async def _handle_init(self):
        """处理初始化命令"""
        print("正在初始化智能文件管理系统...")
        print("系统初始化完成!")
        print(f"数据库: {settings.DATABASE_URL}")
        print(f"日志级别: {settings.LOG_LEVEL}")
    
    async def _handle_scan(self, args):
        """处理扫描命令"""
        directory = args.directory
        user_id = args.user
        
        if not os.path.exists(directory):
            print(f"错误: 目录不存在 - {directory}")
            return
        
        print(f"正在扫描目录: {directory}")
        print(f"用户ID: {user_id}")
        
        try:
            files = await self.app.scan_and_classify_directory(directory, user_id)
            print(f"扫描完成! 共处理 {len(files)} 个文件")
            
            # 显示分类统计
            from app.utils.ai_classifier import AIFileClassifier
            classifier = AIFileClassifier(self.app.category_service, self.app.log_service)
            stats = await classifier.get_classification_stats()
            
            print("\n分类统计:")
            for category, count in stats.items():
                print(f"  {category}: {count} 个文件")
                
        except Exception as e:
            print(f"扫描过程中出现错误: {e}")
    
    async def _handle_config(self, args):
        """处理配置命令"""
        if not args.config_command:
            print("请指定配置子命令 (user 或 cloud)")
            return
        
        if args.config_command == 'user':
            await self._handle_user_config(args)
        elif args.config_command == 'cloud':
            await self._handle_cloud_config(args)
    
    async def _handle_user_config(self, args):
        """处理用户配置"""
        user_id = args.user
        
        try:
            # 获取现有用户配置
            user_config = await self.app.user_service.get_user_config(user_id)
            
            if not user_config:
                # 创建新用户配置
                from app.models.user_config_model import UserConfigCreate
                user_create = UserConfigCreate(user_id=user_id, watch_directories=[], ignore_patterns=[])
                user_config = await self.app.user_service.create_user_config(user_create)
                print(f"创建新用户配置: {user_id}")
            
            # 处理添加目录
            if args.add_dir:
                if os.path.exists(args.add_dir):
                    updated_config = await self.app.user_service.add_watch_directory(user_id, args.add_dir)
                    if updated_config:
                        print(f"已添加监控目录: {args.add_dir}")
                    else:
                        print(f"添加监控目录失败: {args.add_dir}")
                else:
                    print(f"错误: 目录不存在 - {args.add_dir}")
            
            # 处理移除目录
            if args.remove_dir:
                updated_config = await self.app.user_service.remove_watch_directory(user_id, args.remove_dir)
                if updated_config:
                    print(f"已移除监控目录: {args.remove_dir}")
                else:
                    print(f"移除监控目录失败: {args.remove_dir}")
            
            # 显示当前配置
            user_config = await self.app.user_service.get_user_config(user_id)
            if user_config:
                print(f"\n用户配置 ({user_id}):")
                print(f"  监控目录: {user_config.watch_directories}")
                print(f"  忽略模式: {user_config.ignore_patterns}")
                
        except Exception as e:
            print(f"用户配置操作失败: {e}")
    
    async def _handle_cloud_config(self, args):
        """处理云端存储配置"""
        user_id = args.user
        print(f"云端存储配置管理 (用户: {user_id})")
        print("注意: 此功能需要进一步实现具体的云端存储配置逻辑")
    
    async def _handle_sync(self, args):
        """处理同步命令"""
        user_id = args.user
        print(f"正在同步文件到云端 (用户: {user_id})...")
        
        try:
            await self.app.sync_files_to_cloud(user_id)
            print("云端同步完成!")
        except Exception as e:
            print(f"同步过程中出现错误: {e}")
    
    async def _handle_status(self):
        """处理状态命令"""
        print("智能文件管理系统状态:")
        print(f"  数据库: {settings.DATABASE_URL}")
        print(f"  日志级别: {settings.LOG_LEVEL}")
        
        try:
            # 显示数据库状态
            db = await self.app.db
            collections = await db.list_collection_names()
            print(f"  数据库集合: {collections}")
            
            # 显示文件统计
            from bson import ObjectId
            file_count = await db.files.count_documents({})
            print(f"  文件总数: {file_count}")
            
            # 显示分类统计
            category_count = await db.categories.count_documents({})
            print(f"  分类规则数: {category_count}")
            
        except Exception as e:
            print(f"  状态查询失败: {e}")
    
    async def _handle_list(self, args):
        """处理列表命令"""
        if args.type == 'files':
            await self._list_files(args)
        elif args.type == 'categories':
            await self._list_categories(args)
    
    async def _list_files(self, args):
        """列出文件"""
        try:
            if args.category:
                files = await self.app.category_service.get_files_by_category(args.category)
                print(f"分类 '{args.category}' 下的文件:")
            else:
                from bson import ObjectId
                files_cursor = self.app.db.files.find({"is_deleted": False})
                files_data = await files_cursor.to_list(length=None)
                from app.models.file_model import FileMetadata
                files = [FileMetadata(**file_data) for file_data in files_data]
                print("所有文件:")
            
            for file in files:
                categories_str = ", ".join(file.categories) if file.categories else "未分类"
                print(f"  {file.file_name} ({file.file_type}) - {categories_str}")
                print(f"    路径: {file.file_path}")
                print(f"    大小: {file.file_size} 字节")
                print(f"    修改时间: {file.modified_at}")
                print()
                
        except Exception as e:
            print(f"列出文件时出现错误: {e}")
    
    async def _list_categories(self, args):
        """列出分类"""
        try:
            categories = await self.app.category_service.get_all_categories()
            print("所有分类规则:")
            
            for category in categories:
                status = "启用" if category.is_active else "禁用"
                print(f"  {category.category_name} [{status}]")
                print(f"    描述: {category.description}")
                print(f"    文件类型: {category.file_types}")
                print(f"    关键词: {category.keywords}")
                print(f"    优先级: {category.priority}")
                print()
                
        except Exception as e:
            print(f"列出分类时出现错误: {e}")

def main():
    """主函数"""
    cli = SmartFileManagerCLI()
    asyncio.run(cli.run())

if __name__ == '__main__':
    main()
