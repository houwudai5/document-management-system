# 开发指南

本文档为开发者提供了智能文件资源管理系统的开发指南，包括开发环境搭建、代码规范、测试流程等内容。

## 开发环境搭建

### 环境要求

- Python 3.8+
- MongoDB 4.4+
- Redis 6.0+
- Node.js 14+（用于前端开发）
- Docker（可选，用于容器化开发）

### 本地开发环境

1. **克隆项目**
```bash
git clone https://github.com/yourusername/smart-file-manager.git
cd smart-file-manager
```

2. **创建虚拟环境**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

3. **安装开发依赖**
```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

4. **配置开发环境**
```bash
cp .env.example .env
# 编辑 .env 文件，配置开发环境参数
```

5. **启动开发服务器**
```bash
# 启动开发服务器（带热重载）
make dev

# 或者直接运行
python run.py dev --reload
```

## 项目结构

```
smart-file-manager/
├── app/                    # 主应用目录
│   ├── api/               # API接口
│   │   ├── __init__.py
│   │   ├── files.py       # 文件管理API
│   │   ├── categories.py  # 分类管理API
│   │   ├── users.py       # 用户管理API
│   │   ├── cloud_storage.py # 云存储API
│   │   └── logs.py        # 日志API
│   ├── core/              # 核心组件
│   │   ├── __init__.py
│   │   ├── config.py      # 配置管理
│   │   ├── database.py    # 数据库连接
│   │   └── app.py         # 应用工厂
│   ├── models/            # 数据模型
│   │   ├── __init__.py
│   │   ├── file_model.py  # 文件模型
│   │   ├── category_model.py # 分类模型
│   │   ├── user_config_model.py # 用户配置模型
│   │   ├── cloud_storage_model.py # 云存储模型
│   │   └── log_model.py   # 日志模型
│   ├── services/          # 业务逻辑服务
│   │   ├── __init__.py
│   │   ├── file_service.py # 文件服务
│   │   ├── category_service.py # 分类服务
│   │   ├── user_service.py # 用户服务
│   │   ├── cloud_storage_service.py # 云存储服务
│   │   └── log_service.py # 日志服务
│   ├── utils/             # 工具函数
│   │   ├── __init__.py
│   │   ├── file_scanner.py # 文件扫描器
│   │   ├── ai_classifier.py # AI分类器
│   │   ├── cloud_storage.py # 云存储工具
│   │   └── task_manager.py # 任务管理器
│   ├── cli.py            # 命令行工具
│   └── main.py           # 应用入口
├── frontend/             # 前端文件
│   ├── index.html
│   ├── style.css
│   └── script.js
├── tests/                # 测试文件
│   ├── __init__.py
│   ├── test_basic_functionality.py
│   └── test_system.py
├── docs/                 # 文档
├── scripts/              # 脚本文件
├── requirements.txt      # 生产依赖
├── requirements-dev.txt  # 开发依赖
├── Dockerfile           # Docker配置
├── docker-compose.yml   # Docker Compose配置
├── Makefile             # Makefile脚本
├── run.py              # 启动脚本
└── README.md           # 项目说明
```

## 代码规范

### Python代码规范

1. **遵循PEP 8规范**
   - 使用4个空格缩进
   - 行长度不超过79个字符
   - 使用下划线命名法

2. **类型注解**
```python
from typing import Optional, List
from pydantic import BaseModel

class FileModel(BaseModel):
    name: str
    path: str
    size: int
    category: Optional[str] = None
```

3. **文档字符串**
```python
def get_file_by_id(file_id: str) -> Optional[FileModel]:
    """
    根据文件ID获取文件信息
    
    Args:
        file_id (str): 文件ID
        
    Returns:
        Optional[FileModel]: 文件信息，如果未找到则返回None
        
    Raises:
        ValueError: 当file_id无效时抛出
    """
    # 实现代码
    pass
```

### Git提交规范

使用约定式提交（Conventional Commits）：

```
<type>(<scope>): <subject>

<body>

<footer>
```

**提交类型:**
- `feat`: 新功能
- `fix`: 修复bug
- `docs`: 文档更新
- `style`: 代码格式调整
- `refactor`: 代码重构
- `perf`: 性能优化
- `test`: 测试相关
- `chore`: 构建过程或辅助工具的变动

**示例:**
```
feat(api): 添加文件批量删除功能

- 实现批量删除API接口
- 添加批量删除服务层逻辑
- 更新API文档

Closes #123
```

## 开发流程

### 功能开发流程

1. **创建功能分支**
```bash
git checkout -b feat/new-feature
```

2. **编写代码**
   - 实现功能逻辑
   - 添加类型注解
   - 编写文档字符串

3. **编写测试**
```python
def test_create_file():
    """测试创建文件功能"""
    # 准备测试数据
    file_data = {
        "name": "test.txt",
        "path": "/test/test.txt",
        "size": 1024
    }
    
    # 执行测试
    result = file_service.create_file(file_data)
    
    # 断言结果
    assert result.name == "test.txt"
    assert result.size == 1024
```

4. **运行测试**
```bash
# 运行所有测试
make test

# 运行特定测试文件
python -m pytest tests/test_file_service.py

# 运行特定测试函数
python -m pytest tests/test_file_service.py::test_create_file
```

5. **代码检查**
```bash
# 运行代码风格检查
make check

# 运行安全检查
make security

# 格式化代码
make format
```

6. **提交代码**
```bash
git add .
git commit -m "feat: 实现新功能"
git push origin feat/new-feature
```

## API开发

### 添加新的API端点

1. **在api目录下创建或修改相应的API文件**
```python
# app/api/files.py
from fastapi import APIRouter, Depends
from app.services.file_service import FileService
from app.models.file_model import FileModel

router = APIRouter()

@router.post("/", response_model=FileModel)
async def create_file(file_data: FileModel, service: FileService = Depends()):
    """创建新文件"""
    return await service.create_file(file_data)
```

2. **在api/__init__.py中注册路由**
```python
# app/api/__init__.py
from fastapi import APIRouter
from app.api import files, categories, users

api_router = APIRouter()
api_router.include_router(files.router, prefix="/files", tags=["files"])
api_router.include_router(categories.router, prefix="/categories", tags=["categories"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
```

3. **在主应用中包含API路由器**
```python
# app/main.py
from app.api import api_router

app = FastAPI(title="智能文件资源管理系统")
app.include_router(api_router, prefix="/api/v1")
```

## 数据库模型开发

### 创建新的数据模型

1. **在models目录下创建模型文件**
```python
# app/models/tag_model.py
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class TagBase(BaseModel):
    name: str
    description: Optional[str] = None

class TagCreate(TagBase):
    pass

class TagUpdate(TagBase):
    name: Optional[str] = None

class TagInDBBase(TagBase):
    id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class Tag(TagInDBBase):
    pass
```

2. **在数据库服务中实现CRUD操作**
```python
# app/services/tag_service.py
from app.models.tag_model import TagCreate, TagUpdate
from app.core.database import db

class TagService:
    async def create_tag(self, tag_data: TagCreate):
        """创建标签"""
        tag_dict = tag_data.dict()
        tag_dict["created_at"] = datetime.utcnow()
        tag_dict["updated_at"] = datetime.utcnow()
        
        result = await db.tags.insert_one(tag_dict)
        tag_dict["id"] = str(result.inserted_id)
        return tag_dict
    
    async def get_tag_by_id(self, tag_id: str):
        """根据ID获取标签"""
        tag = await db.tags.find_one({"_id": ObjectId(tag_id)})
        if tag:
            tag["id"] = str(tag["_id"])
            del tag["_id"]
        return tag
```

## 前端开发

### 前端文件结构

```
frontend/
├── index.html      # 主页面
├── style.css       # 样式文件
└── script.js       # JavaScript文件
```

### JavaScript开发规范

1. **使用现代JavaScript语法**
```javascript
// 使用async/await
async function fetchFiles() {
    try {
        const response = await fetch('/api/v1/files/');
        const data = await response.json();
        return data.files;
    } catch (error) {
        console.error('获取文件列表失败:', error);
        throw error;
    }
}

// 使用模板字符串
const fileName = 'example.txt';
const message = `文件 ${fileName} 已上传成功`;
```

2. **事件处理**
```javascript
// 使用箭头函数避免this绑定问题
document.getElementById('uploadBtn').addEventListener('click', async () => {
    try {
        await uploadFile();
        showMessage('文件上传成功');
    } catch (error) {
        showMessage('文件上传失败: ' + error.message, 'error');
    }
});
```

## 测试

### 测试类型

1. **单元测试**
```python
# tests/test_file_service.py
import pytest
from app.services.file_service import FileService
from app.models.file_model import FileCreate

def test_create_file():
    """测试创建文件功能"""
    service = FileService()
    file_data = FileCreate(
        name="test.txt",
        path="/test/test.txt",
        size=1024
    )
    
    result = service.create_file(file_data)
    assert result.name == "test.txt"
    assert result.size == 1024
```

2. **集成测试**
```python
# tests/test_api_integration.py
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_file_api():
    """测试创建文件API"""
    file_data = {
        "name": "test.txt",
        "path": "/test/test.txt",
        "size": 1024
    }
    
    response = client.post("/api/v1/files/", json=file_data)
    assert response.status_code == 200
    assert response.json()["name"] == "test.txt"
```

### 运行测试

```bash
# 运行所有测试
make test

# 运行特定测试文件
pytest tests/test_file_service.py

# 运行覆盖率报告
pytest --cov=app tests/

# 运行特定测试并显示输出
pytest -s tests/test_file_service.py::test_create_file
```

## 代码质量保证

### 代码检查工具

1. **flake8** - 代码风格检查
```bash
flake8 app/
```

2. **black** - 代码格式化
```bash
black app/
```

3. **isort** - 导入排序
```bash
isort app/
```

4. **mypy** - 类型检查
```bash
mypy app/
```

### 安全检查

1. **bandit** - 安全漏洞检测
```bash
bandit -r app/
```

2. **safety** - 依赖安全检查
```bash
safety check
```

## CI/CD集成

### GitHub Actions配置

```yaml
# .github/workflows/ci.yml
name: CI

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v2
    
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: 3.8
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
        pip install -r requirements-dev.txt
    
    - name: Run tests
      run: |
        pytest tests/
    
    - name: Run linting
      run: |
        flake8 app/
        black --check app/
```

## 调试技巧

### 日志调试

```python
import logging

logger = logging.getLogger(__name__)

def process_file(file_path: str):
    logger.info(f"开始处理文件: {file_path}")
    try:
        # 处理逻辑
        result = do_something(file_path)
        logger.debug(f"处理结果: {result}")
        return result
    except Exception as e:
        logger.error(f"处理文件失败: {file_path}, 错误: {str(e)}")
        raise
```

### 开发环境调试

```bash
# 启动开发服务器（带调试信息）
make dev-debug

# 或者直接运行
uvicorn app.main:app --reload --log-level debug
```

## 性能优化

### 数据库查询优化

```python
# 使用索引
# 在MongoDB中创建复合索引
db.files.create_index([("category", 1), ("created_at", -1)])

# 使用投影减少数据传输
files = db.files.find(
    {"category": "document"},
    {"name": 1, "size": 1, "created_at": 1}
)
```

### 缓存优化

```python
from redis import Redis
import json

redis_client = Redis()

async def get_file_stats_cached():
    """获取缓存的文件统计信息"""
    cached_data = redis_client.get("file_stats")
    if cached_data:
        return json.loads(cached_data)
    
    # 计算统计数据
    stats = await calculate_file_stats()
    
    # 缓存结果（有效期1小时）
    redis_client.setex("file_stats", 3600, json.dumps(stats))
    return stats
```

## 贡献指南

### 提交Pull Request

1. Fork项目
2. 创建功能分支
3. 提交更改
4. 推送到分支
5. 创建Pull Request

### 代码审查要点

- 代码是否符合规范
- 是否有充分的测试
- 文档是否更新
- 是否有性能问题
- 是否有安全漏洞

## 常见问题

### 开发环境问题

1. **虚拟环境激活失败**
```bash
# Windows
venv\Scripts\activate.bat

# PowerShell
venv\Scripts\Activate.ps1
```

2. **依赖安装失败**
```bash
# 升级pip
python -m pip install --upgrade pip

# 清理缓存重新安装
pip cache purge
pip install -r requirements.txt
```

3. **数据库连接失败**
```bash
# 检查MongoDB服务状态
sudo systemctl status mongodb

# 检查Redis服务状态
sudo systemctl status redis
```

---

© 2025 智能文件资源管理系统
