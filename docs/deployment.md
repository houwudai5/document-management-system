# 部署指南

本文档详细介绍如何在生产环境中部署智能文件资源管理系统。

## 部署方式

系统支持多种部署方式：

1. **Docker部署**（推荐）
2. **传统部署**
3. **云平台部署**

## Docker部署（推荐）

### 环境要求

- Docker 20.10+
- Docker Compose 1.29+

### 部署步骤

1. **克隆项目**
```bash
git clone https://github.com/yourusername/smart-file-manager.git
cd smart-file-manager
```

2. **配置环境变量**
```bash
# 复制示例配置文件
cp .env.example .env

# 编辑配置文件
nano .env
```

3. **构建镜像**
```bash
# 构建所有服务镜像
docker-compose build
```

4. **启动服务**
```bash
# 启动所有服务
docker-compose up -d

# 查看服务状态
docker-compose ps
```

5. **初始化数据库**
```bash
# 运行数据库初始化脚本
docker-compose exec app python run.py init-db
```

6. **访问应用**
- 应用: http://localhost:8000
- API文档: http://localhost:8000/docs

### Docker Compose配置说明

```yaml
version: '3.8'

services:
  # 应用服务
  app:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=mongodb://mongo:27017/smartfilemanager
      - REDIS_URL=redis://redis:6379/0
    depends_on:
      - mongo
      - redis
    volumes:
      - ./data:/app/data

  # MongoDB数据库
  mongo:
    image: mongo:4.4
    environment:
      - MONGO_INITDB_ROOT_USERNAME=admin
      - MONGO_INITDB_ROOT_PASSWORD=password
    volumes:
      - mongo_data:/data/db

  # Redis缓存
  redis:
    image: redis:6.2-alpine
    volumes:
      - redis_data:/data

  # 前端服务（可选）
  frontend:
    build: ./frontend
    ports:
      - "80:80"
    depends_on:
      - app

volumes:
  mongo_data:
  redis_data:
```

### 环境变量配置

在 `.env` 文件中配置以下关键参数：

```env
# 应用配置
PROJECT_NAME=智能文件资源管理系统
PROJECT_VERSION=1.0.0
API_V1_STR=/api/v1
SECRET_KEY=your-production-secret-key-here
DEBUG=False
LOG_LEVEL=INFO

# 数据库配置
DATABASE_URL=mongodb://admin:password@mongo:27017/smartfilemanager?authSource=admin

# Redis配置
REDIS_URL=redis://redis:6379/0

# 云存储配置（根据需要配置）
ALIYUN_ACCESS_KEY_ID=your-aliyun-access-key-id
ALIYUN_ACCESS_KEY_SECRET=your-aliyun-access-key-secret

# 监控目录配置
HOST_WATCH_DIR=/app/data/watch
```

## 传统部署

### 环境要求

- Python 3.8+
- MongoDB 4.4+
- Redis 6.0+
- Nginx（可选，用于反向代理）

### 部署步骤

1. **安装系统依赖**
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install python3 python3-pip mongodb redis-server nginx

# CentOS/RHEL
sudo yum install python3 python3-pip mongodb redis nginx
```

2. **克隆项目**
```bash
git clone https://github.com/yourusername/smart-file-manager.git
cd smart-file-manager
```

3. **创建虚拟环境**
```bash
python3 -m venv venv
source venv/bin/activate
```

4. **安装Python依赖**
```bash
pip install -r requirements.txt
```

5. **配置环境变量**
```bash
cp .env.example .env
nano .env
```

6. **初始化数据库**
```bash
python run.py init-db
```

7. **启动服务**
```bash
# 使用Gunicorn启动应用
gunicorn -w 4 -b 0.0.0.0:8000 app.main:app

# 或使用Uvicorn（开发）
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

8. **配置Nginx（可选）**
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

## 云平台部署

### AWS部署

1. **创建EC2实例**
   - 选择Ubuntu 20.04 LTS AMI
   - 配置安全组，开放端口80、443、22

2. **安装Docker**
```bash
sudo apt update
sudo apt install docker.io docker-compose
sudo usermod -aG docker ubuntu
```

3. **部署应用**
```bash
git clone https://github.com/yourusername/smart-file-manager.git
cd smart-file-manager
docker-compose up -d
```

### Azure部署

1. **创建虚拟机**
   - 选择Ubuntu 20.04 LTS镜像
   - 配置网络安全组

2. **安装Docker**
```bash
sudo apt update
sudo apt install docker.io docker-compose
sudo usermod -aG docker $USER
```

3. **部署应用**
```bash
git clone https://github.com/yourusername/smart-file-manager.git
cd smart-file-manager
docker-compose up -d
```

### Google Cloud Platform部署

1. **创建Compute Engine实例**
   - 选择Ubuntu 20.04 LTS镜像
   - 配置防火墙规则

2. **安装Docker**
```bash
sudo apt update
sudo apt install docker.io docker-compose
sudo usermod -aG docker $USER
```

3. **部署应用**
```bash
git clone https://github.com/yourusername/smart-file-manager.git
cd smart-file-manager
docker-compose up -d
```

## 数据库部署

### MongoDB部署

#### Docker方式（推荐）
```yaml
# docker-compose.yml中已包含
mongo:
  image: mongo:4.4
  environment:
    - MONGO_INITDB_ROOT_USERNAME=admin
    - MONGO_INITDB_ROOT_PASSWORD=password
  volumes:
    - mongo_data:/data/db
```

#### 传统方式
```bash
# Ubuntu/Debian
sudo apt install mongodb

# 启动MongoDB
sudo systemctl start mongodb
sudo systemctl enable mongodb
```

### Redis部署

#### Docker方式（推荐）
```yaml
# docker-compose.yml中已包含
redis:
  image: redis:6.2-alpine
  volumes:
    - redis_data:/data
```

#### 传统方式
```bash
# Ubuntu/Debian
sudo apt install redis-server

# 启动Redis
sudo systemctl start redis
sudo systemctl enable redis
```

## 性能优化

### 应用层优化

1. **使用连接池**
```env
# 数据库连接池配置
DB_MAX_CONNECTIONS=20
DB_MIN_CONNECTIONS=5

# Redis连接池配置
REDIS_MAX_CONNECTIONS=20
REDIS_MIN_CONNECTIONS=5
```

2. **启用缓存**
```env
# 启用Redis缓存
CACHE_ENABLED=True
CACHE_TTL=3600
```

3. **调整工作进程数**
```bash
# Gunicorn工作进程数
gunicorn -w $(nproc) -b 0.0.0.0:8000 app.main:app
```

### 数据库优化

1. **创建索引**
```javascript
// 在MongoDB中创建索引
db.files.createIndex({"category": 1})
db.files.createIndex({"extension": 1})
db.files.createIndex({"created_at": -1})
```

2. **定期备份**
```bash
# MongoDB备份脚本
mongodump --host localhost --port 27017 --username admin --password password --db smartfilemanager
```

### 网络优化

1. **使用CDN**
   - 静态文件使用CDN加速
   - 配置缓存策略

2. **启用HTTPS**
   - 使用Let's Encrypt免费SSL证书
   - 配置Nginx HTTPS

```nginx
server {
    listen 443 ssl;
    server_name your-domain.com;

    ssl_certificate /path/to/cert.pem;
    ssl_certificate_key /path/to/private.key;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

## 监控和日志

### 系统监控

1. **Docker监控**
```bash
# 查看容器资源使用情况
docker stats

# 查看容器日志
docker-compose logs -f
```

2. **应用监控**
```bash
# 查看应用日志
tail -f logs/app.log

# 查看错误日志
tail -f logs/error.log
```

### 健康检查

```bash
# 检查应用健康状态
curl -f http://localhost:8000/api/v1/health/

# 检查数据库连接
curl -f http://localhost:8000/api/v1/health/database

# 检查Redis连接
curl -f http://localhost:8000/api/v1/health/redis
```

## 备份和恢复

### 数据备份

1. **MongoDB备份**
```bash
# 创建备份
docker-compose exec mongo mongodump --username admin --password password --db smartfilemanager --out /backup

# 复制备份到本地
docker cp smart-file-manager_mongo_1:/backup ./backup
```

2. **配置文件备份**
```bash
# 备份配置文件
cp .env .env.backup
cp docker-compose.yml docker-compose.yml.backup
```

### 数据恢复

1. **MongoDB恢复**
```bash
# 复制备份到容器
docker cp ./backup smart-file-manager_mongo_1:/backup

# 恢复数据
docker-compose exec mongo mongorestore --username admin --password password --db smartfilemanager /backup/smartfilemanager
```

## 故障排除

### 常见问题

1. **服务无法启动**
   - 检查端口是否被占用
   - 检查环境变量配置
   - 查看日志文件

2. **数据库连接失败**
   - 检查MongoDB服务状态
   - 验证数据库连接字符串
   - 检查防火墙设置

3. **云存储同步失败**
   - 验证云存储配置
   - 检查网络连接
   - 查看同步日志

### 日志查看

```bash
# 查看所有服务日志
docker-compose logs -f

# 查看特定服务日志
docker-compose logs -f app

# 查看最近的日志
docker-compose logs --tail 100 app
```

## 安全配置

### 防火墙配置

```bash
# Ubuntu/Debian ufw
sudo ufw allow 22/tcp
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw enable
```

### SSL证书配置

使用Let's Encrypt获取免费SSL证书：

```bash
# 安装Certbot
sudo apt install certbot

# 获取证书
sudo certbot certonly --standalone -d your-domain.com

# 自动续期
sudo crontab -e
# 添加以下行：
# 0 12 * * * /usr/bin/certbot renew --quiet
```

## 升级和维护

### 版本升级

1. **备份当前版本**
```bash
# 备份数据库
docker-compose exec mongo mongodump --username admin --password password --db smartfilemanager --out /backup

# 备份配置文件
cp .env .env.backup
```

2. **拉取最新代码**
```bash
git pull origin main
```

3. **更新依赖**
```bash
docker-compose build
```

4. **重启服务**
```bash
docker-compose down
docker-compose up -d
```

### 定期维护

1. **清理日志文件**
```bash
# 清理7天前的日志
find logs/ -name "*.log" -mtime +7 -delete
```

2. **清理临时文件**
```bash
# 清理临时文件
rm -rf /tmp/smart-file-manager-*
```

3. **数据库维护**
```bash
# MongoDB压缩
docker-compose exec mongo mongo --username admin --password password --eval "db.runCommand({compact: 'files'})"
```

---

© 2025 智能文件资源管理系统
