# 快速开始指南

本指南将帮助您快速安装和启动智能文件资源管理系统。

## 系统要求

- Python 3.8 或更高版本
- MongoDB 4.4 或更高版本
- Redis 6.0 或更高版本
- 至少 4GB RAM
- 至少 10GB 可用磁盘空间

## 安装步骤

### 1. 克隆项目

```bash
git clone https://github.com/yourusername/smart-file-manager.git
cd smart-file-manager
```

### 2. 创建虚拟环境（推荐）

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### 3. 安装依赖

```bash
# 安装生产依赖
pip install -r requirements.txt

# 安装开发依赖（可选）
pip install -r requirements-dev.txt
```

### 4. 配置环境变量

```bash
# 复制示例配置文件
cp .env.example .env

# 编辑配置文件以适应您的环境
nano .env  # 或使用其他文本编辑器
```

### 5. 初始化数据库

```bash
# 运行数据库初始化脚本
python run.py init-db
```

## 启动服务

### 开发模式

```bash
# 启动开发服务器（带热重载）
make dev

# 或者直接运行
python run.py dev --reload
```

### 生产模式

```bash
# 启动生产服务器
make prod

# 或者直接运行
python run.py prod
```

### Docker部署（推荐）

```bash
# 构建Docker镜像
make build

# 启动所有服务
make up

# 查看服务状态
make logs
```

## 验证安装

1. 打开浏览器访问 `http://localhost:8000`
2. 您应该能看到系统的欢迎页面
3. 访问 `http://localhost:8000/docs` 查看API文档

## 基本使用

### 命令行工具

系统提供了一个命令行工具 `smart-fm`：

```bash
# 查看帮助信息
python run.py cli --help

# 扫描指定目录
python run.py cli scan /path/to/your/directory

# 同步云端文件
python run.py cli sync

# 查看系统统计信息
python run.py cli stats
```

### Web界面

1. 在浏览器中打开 `http://localhost:8000`
2. 使用默认管理员账户登录：
   - 用户名: admin
   - 密码: admin123
3. 在设置中配置监控目录和云存储账户
4. 开始使用系统的各项功能

## 下一步

- [配置说明](configuration.md) - 详细了解如何配置系统
- [API参考](api.md) - 查看完整的API文档
- [部署指南](deployment.md) - 了解生产环境部署方案

## 故障排除

如果遇到问题，请查看 [故障排除](troubleshooting.md) 文档或在GitHub上提交Issue。

---

© 2025 智能文件资源管理系统
