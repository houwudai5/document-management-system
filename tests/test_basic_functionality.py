import os
import sys
import asyncio
import tempfile
import shutil
from pathlib import Path

# 将项目根目录添加到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.core.app import SmartFileManagerApp
from app.models.category_model import CategoryCreate

async def test_basic_functionality():
    """测试基本功能"""
    print("开始测试智能文件管理系统...")
    
    # 创建临时目录用于测试
    temp_dir = tempfile.mkdtemp(prefix="smart_fm_test_")
    print(f"创建临时测试目录: {temp_dir}")
    
    try:
        # 创建一些测试文件
        test_files = [
            ("document.txt", "这是一个文本文件的内容"),
            ("image.jpg", b"fake image data"),
            ("code.py", "print('Hello, World!')"),
            ("archive.zip", b"fake zip data"),
        ]
        
        for filename, content in test_files:
            file_path = os.path.join(temp_dir, filename)
            if isinstance(content, str):
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)
            else:
                with open(file_path, 'wb') as f:
                    f.write(content)
        
        print(f"创建了 {len(test_files)} 个测试文件")
        
        # 初始化应用
        app = SmartFileManagerApp()
        await app.initialize()
        print("应用初始化完成")
        
        # 扫描并分类文件
        print("开始扫描和分类文件...")
        classified_files = await app.scan_and_classify_directory(temp_dir)
        print(f"扫描完成，处理了 {len(classified_files)} 个文件")
        
        # 显示分类结果
        print("\n分类结果:")
        for file in classified_files:
            categories_str = ", ".join(file.categories) if file.categories else "未分类"
            print(f"  {file.file_name}: {categories_str}")
        
        # 显示分类统计
        from app.utils.ai_classifier import AIFileClassifier
        classifier = AIFileClassifier(app.category_service, app.log_service)
        stats = await classifier.get_classification_stats()
        
        print("\n分类统计:")
        for category, count in stats.items():
            print(f"  {category}: {count} 个文件")
        
        # 测试用户配置
        print("\n测试用户配置...")
        user_config = await app.user_service.get_user_config("default")
        if user_config:
            print(f"用户配置: 监控目录 {user_config.watch_directories}, 忽略模式 {user_config.ignore_patterns}")
        else:
            print("未找到默认用户配置")
        
        # 测试添加监控目录
        updated_config = await app.user_service.add_watch_directory("default", temp_dir)
        if updated_config:
            print(f"已添加监控目录: {temp_dir}")
        
        print("\n基本功能测试完成!")
        return True
        
    except Exception as e:
        print(f"测试过程中出现错误: {e}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        # 清理临时目录
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir)
            print(f"清理临时目录: {temp_dir}")

if __name__ == "__main__":
    result = asyncio.run(test_basic_functionality())
    sys.exit(0 if result else 1)
