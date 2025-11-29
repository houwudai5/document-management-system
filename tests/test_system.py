"""
智能文件资源管理系统测试文件
"""

import unittest
import os
import sys
from pathlib import Path

# 将项目根目录添加到Python路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

class TestSmartFileManager(unittest.TestCase):
    """智能文件管理系统测试类"""
    
    def setUp(self):
        """测试前准备"""
        self.test_dir = project_root / "test_data"
        self.test_dir.mkdir(exist_ok=True)
        
    def tearDown(self):
        """测试后清理"""
        if self.test_dir.exists():
            import shutil
            shutil.rmtree(self.test_dir)
    
    def test_project_structure(self):
        """测试项目结构完整性"""
        # 检查主要目录是否存在
        required_dirs = ["app", "frontend", "tests"]
        for dir_name in required_dirs:
            dir_path = project_root / dir_name
            self.assertTrue(dir_path.exists(), f"目录 {dir_name} 不存在")
    
    def test_app_structure(self):
        """测试应用目录结构"""
        app_dir = project_root / "app"
        required_subdirs = ["api", "core", "models", "services", "utils"]
        
        for subdir in required_subdirs:
            subdir_path = app_dir / subdir
            self.assertTrue(subdir_path.exists(), f"应用子目录 {subdir} 不存在")
    
    def test_core_modules(self):
        """测试核心模块"""
        core_dir = project_root / "app" / "core"
        required_files = ["config.py", "database.py", "app.py"]
        
        for file_name in required_files:
            file_path = core_dir / file_name
            self.assertTrue(file_path.exists(), f"核心文件 {file_name} 不存在")
    
    def test_model_modules(self):
        """测试模型模块"""
        models_dir = project_root / "app" / "models"
        required_files = [
            "__init__.py",
            "file_model.py", 
            "category_model.py",
            "user_config_model.py",
            "cloud_storage_model.py",
            "log_model.py"
        ]
        
        for file_name in required_files:
            file_path = models_dir / file_name
            self.assertTrue(file_path.exists(), f"模型文件 {file_name} 不存在")
    
    def test_service_modules(self):
        """测试服务模块"""
        services_dir = project_root / "app" / "services"
        required_files = [
            "__init__.py",
            "file_service.py",
            "category_service.py",
            "user_service.py",
            "cloud_storage_service.py",
            "log_service.py"
        ]
        
        for file_name in required_files:
            file_path = services_dir / file_name
            self.assertTrue(file_path.exists(), f"服务文件 {file_name} 不存在")
    
    def test_utility_modules(self):
        """测试工具模块"""
        utils_dir = project_root / "app" / "utils"
        required_files = [
            "__init__.py",
            "file_scanner.py",
            "ai_classifier.py",
            "cloud_storage.py",
            "task_manager.py"
        ]
        
        for file_name in required_files:
            file_path = utils_dir / file_name
            self.assertTrue(file_path.exists(), f"工具文件 {file_name} 不存在")
    
    def test_api_modules(self):
        """测试API模块"""
        api_dir = project_root / "app" / "api"
        required_files = [
            "__init__.py",
            "files.py",
            "categories.py",
            "users.py",
            "cloud_storage.py",
            "logs.py"
        ]
        
        for file_name in required_files:
            file_path = api_dir / file_name
            self.assertTrue(file_path.exists(), f"API文件 {file_name} 不存在")
    
    def test_frontend_files(self):
        """测试前端文件"""
        frontend_dir = project_root / "frontend"
        required_files = ["index.html", "style.css", "script.js"]
        
        for file_name in required_files:
            file_path = frontend_dir / file_name
            self.assertTrue(file_path.exists(), f"前端文件 {file_name} 不存在")
    
    def test_configuration_files(self):
        """测试配置文件"""
        required_files = [
            "requirements.txt",
            "requirements-dev.txt",
            ".env.example",
            "Dockerfile",
            "docker-compose.yml",
            "Makefile",
            "run.py",
            "README.md"
        ]
        
        for file_name in required_files:
            file_path = project_root / file_name
            self.assertTrue(file_path.exists(), f"配置文件 {file_name} 不存在")
    
    def test_cli_module(self):
        """测试命令行工具"""
        cli_file = project_root / "app" / "cli.py"
        self.assertTrue(cli_file.exists(), "命令行工具文件 cli.py 不存在")
    
    def test_main_module(self):
        """测试主应用模块"""
        main_file = project_root / "app" / "main.py"
        self.assertTrue(main_file.exists(), "主应用文件 main.py 不存在")

    def test_entry_point(self):
        """测试入口点"""
        run_script = project_root / "run.py"
        self.assertTrue(run_script.exists(), "运行脚本 run.py 不存在")

if __name__ == '__main__':
    # 运行测试
    unittest.main(verbosity=2)
