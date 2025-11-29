# 智能文件资源管理系统

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Docker](https://img.shields.io/badge/docker-supported-blue)](Dockerfile)

## 项目简介

智能文件资源管理系统是一个基于AI技术的智能文件分类、管理和同步解决方案。该系统能够自动识别和分类各种类型的文件，支持多平台云端同步，并提供实时监控和智能搜索功能。

## 核心功能

### 🤖 AI智能分类
- 利用先进的AI算法自动识别和分类文件
- 支持文档、图片、音视频等多种文件类型
- 自动提取文件元数据和内容特征

### ☁️ 多平台云端同步
- 支持阿里云、百度云、OneDrive、Google Drive等多个云存储平台
- 实现文件的自动同步和备份
- 确保数据安全和一致性

### 🔍 智能搜索
- 强大的全文搜索引擎
- 支持按文件名、内容、标签等多种方式快速查找
- 提高工作效率和文件检索速度

### ⚡ 实时监控
- 实时监控指定目录的文件变化
- 自动处理新增、修改、删除的文件
- 无需手动操作，全自动处理

### 📊 数据可视化
- 直观的仪表板展示文件统计信息
- 存储使用情况和分类分布展示
- 帮助用户更好地了解文件管理状况

### 🔒 安全保障
- 完善的权限控制机制
- 详细的日志记录和操作审计
- 确保文件访问的安全性

## 技术架构

### 后端技术栈
- **Python 3.8+**: 主要开发语言
- **FastAPI**: 高性能Web框架
- **MongoDB**: 主要数据存储
- **Redis**: 缓存和消息队列
- **Celery**: 异步任务处理

### 前端技术栈
- **HTML5/CSS3/JavaScript**: 基础前端技术
- **响应式设计**: 支持多设备访问

### AI技术
- **自然语言处理**: 文件内容分析
- **计算机视觉**: 图像文件识别
- **机器学习**: 智能分类算法

### 部署方案
- **Docker**: 容器化部署
- **Docker Compose**: 多容器应用编排
- **Nginx**: 反向代理和负载均衡

## 快速开始

### 环境要求
- Python 3.8+
- MongoDB 4.4+
- Redis 6.0+
- Docker (可选，用于容器化部署)

### 安装步骤

1. **克隆项目**
```bash
git clone <repository-url>
cd smart-file-manager
```

2. **安装依赖**
```bash
# 安装生产依赖
pip install -r requirements.txt

# 安装开发依赖
pip install -r requirements-dev.txt
```

3. **配置环境变量**
```bash
# 复制示例配置文件
cp .env.example .env

# 编辑配置文件
vim .env
```

4. **启动服务**
```bash
# 开发模式启动
make dev

# 生产模式启动
make prod
```

### Docker部署

```bash
# 构建镜像
make build

# 启动服务
make up

# 查看日志
make logs
```

## 项目结构

```
smart-file-manager/
├── app/                    # 主应用目录
│   ├── api/               # API接口
│   ├── core/              # 核心配置和应用
│   ├── models/            # 数据模型
│   ├── services/          # 业务逻辑服务
│   ├── utils/             # 工具函数
│   ├── cli.py            # 命令行工具
│   └── main.py           # 应用入口
├── frontend/             # 前端文件
├── tests/                # 测试文件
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

## 命令行工具

系统提供了一个命令行工具 `smart-fm`，支持以下命令：

```bash
# 查看帮助
python run.py cli --help

# 扫描目录
python run.py cli scan /path/to/directory

# 同步文件
python run.py cli sync

# 查看统计信息
python run.py cli stats
```

## 开发指南

### 代码规范
- 遵循PEP 8代码规范
- 使用类型注解
- 编写单元测试

### 测试
```bash
# 运行测试
make test

# 运行代码检查
make check

# 运行安全检查
make security
```

### 代码格式化
```bash
# 格式化代码
make format
```

## API文档

启动服务后，访问 `http://localhost:8000/docs` 查看自动生成的API文档。

## 文档中心

了解更多关于智能文件资源管理系统的详细信息，请查阅我们的完整文档：

- [快速开始指南](docs/quickstart.md) - 安装和启动系统的详细步骤
- [配置说明](docs/configuration.md) - 系统配置参数详解
- [API参考](docs/api.md) - 完整的API接口文档
- [部署指南](docs/deployment.md) - 生产环境部署方案
- [开发指南](docs/development.md) - 开发环境搭建和开发流程
- [故障排除](docs/troubleshooting.md) - 常见问题和解决方案


## 贡献指南

欢迎任何形式的贡献！请遵循以下步骤：

1. Fork 项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 联系方式

项目维护者: [Your Name] - your.email@example.com

项目链接: [https://github.com/yourusername/smart-file-manager](https://github.com/yourusername/smart-file-manager)
