# 配置说明

本文档详细介绍智能文件资源管理系统的配置选项。

## 环境变量配置

系统使用 `.env` 文件来管理配置。请复制 `.env.example` 文件并根据您的环境进行修改：

```bash
cp .env.example .env
```

### 应用配置

| 配置项 | 描述 | 默认值 | 示例 |
|--------|------|--------|------|
| PROJECT_NAME | 项目名称 | 智能文件资源管理系统 | MyFileManager |
| PROJECT_VERSION | 项目版本 | 1.0.0 | 2.0.0 |
| API_V1_STR | API基础路径 | /api/v1 | /api/v2 |
| SECRET_KEY | 密钥 | your-secret-key-here-change-in-production | mysecretpassword |
| DEBUG | 调试模式 | True | False |
| LOG_LEVEL | 日志级别 | INFO | DEBUG |

### 数据库配置

| 配置项 | 描述 | 默认值 | 示例 |
|--------|------|--------|------|
| DATABASE_URL | MongoDB连接字符串 | mongodb://admin:password@localhost:27017/smartfilemanager?authSource=admin | mongodb://user:pass@host:port/db |
| MONGO_USERNAME | MongoDB用户名 | admin | myuser |
| MONGO_PASSWORD | MongoDB密码 | password | mypassword |

### Redis配置

| 配置项 | 描述 | 默认值 | 示例 |
|--------|------|--------|------|
| REDIS_URL | Redis连接字符串 | redis://localhost:6379/0 | redis://user:pass@host:port/db |

### 云存储配置

#### 阿里云配置

| 配置项 | 描述 | 示例 |
|--------|------|------|
| ALIYUN_ACCESS_KEY_ID | 阿里云Access Key ID | LTAI************ |
| ALIYUN_ACCESS_KEY_SECRET | 阿里云Access Key Secret | ************************** |

#### 百度云配置

| 配置项 | 描述 | 示例 |
|--------|------|------|
| BAIDU_ACCESS_KEY_ID | 百度云Access Key ID | 0ef************************* |
| BAIDU_ACCESS_KEY_SECRET | 百度云Access Key Secret | ************************** |

#### OneDrive配置

| 配置项 | 描述 | 示例 |
|--------|------|------|
| ONEDRIVE_CLIENT_ID | OneDrive客户端ID | ************************** |
| ONEDRIVE_CLIENT_SECRET | OneDrive客户端密钥 | ************************** |
| ONEDRIVE_REDIRECT_URI | OneDrive回调URL | http://localhost:8000/api/v1/cloud-storage/onedrive/callback |

#### Google Drive配置

| 配置项 | 描述 | 示例 |
|--------|------|------|
| GOOGLE_DRIVE_CLIENT_ID | Google Drive客户端ID | ************************** |
| GOOGLE_DRIVE_CLIENT_SECRET | Google Drive客户端密钥 | ************************** |
| GOOGLE_DRIVE_REDIRECT_URI | Google Drive回调URL | http://localhost:8000/api/v1/cloud-storage/googledrive/callback |

### 监控配置

| 配置项 | 描述 | 示例 |
|--------|------|------|
| HOST_WATCH_DIR | 本地监控目录路径 | /home/user/Documents |

### 其他配置

| 配置项 | 描述 | 默认值 | 示例 |
|--------|------|--------|------|
| MAX_FILE_SIZE | 最大文件大小限制 | 100MB | 500MB |
| ALLOWED_EXTENSIONS | 允许的文件扩展名 | txt,pdf,doc,docx,xls,xlsx,ppt,pptx,jpg,jpeg,png,gif,mp3,mp4,zip,rar | * |

## 配置文件示例

```env
# 应用配置
PROJECT_NAME=智能文件资源管理系统
PROJECT_VERSION=1.0.0
API_V1_STR=/api/v1
SECRET_KEY=your-secret-key-here-change-in-production
DEBUG=True
LOG_LEVEL=INFO

# 数据库配置
DATABASE_URL=mongodb://admin:password@localhost:27017/smartfilemanager?authSource=admin
MONGO_USERNAME=admin
MONGO_PASSWORD=password

# Redis配置
REDIS_URL=redis://localhost:6379/0

# 阿里云配置
ALIYUN_ACCESS_KEY_ID=your-aliyun-access-key-id
ALIYUN_ACCESS_KEY_SECRET=your-aliyun-access-key-secret

# 百度云配置
BAIDU_ACCESS_KEY_ID=your-baidu-access-key-id
BAIDU_ACCESS_KEY_SECRET=your-baidu-access-key-secret

# OneDrive配置
ONEDRIVE_CLIENT_ID=your-onedrive-client-id
ONEDRIVE_CLIENT_SECRET=your-onedrive-client-secret
ONEDRIVE_REDIRECT_URI=http://localhost:8000/api/v1/cloud-storage/onedrive/callback

# Google Drive配置
GOOGLE_DRIVE_CLIENT_ID=your-google-drive-client-id
GOOGLE_DRIVE_CLIENT_SECRET=your-google-drive-client-secret
GOOGLE_DRIVE_REDIRECT_URI=http://localhost:8000/api/v1/cloud-storage/googledrive/callback

# 监控目录配置
HOST_WATCH_DIR=/path/to/your/watch/directory

# 其他配置
MAX_FILE_SIZE=100MB
ALLOWED_EXTENSIONS=txt,pdf,doc,docx,xls,xlsx,ppt,pptx,jpg,jpeg,png,gif,mp3,mp4,zip,rar
```

## 安全配置建议

### 生产环境配置

在生产环境中，请务必修改以下配置：

1. **更改SECRET_KEY**：使用强随机字符串替换默认值
2. **禁用DEBUG模式**：设置 `DEBUG=False`
3. **使用HTTPS**：确保所有通信都通过HTTPS加密
4. **限制文件上传**：根据实际需求调整 `MAX_FILE_SIZE` 和 `ALLOWED_EXTENSIONS`
5. **定期轮换密钥**：定期更换云存储和其他敏感配置的密钥

### 权限配置

系统支持基于角色的访问控制（RBAC）：

- **管理员**：拥有所有权限
- **普通用户**：可以查看和管理自己的文件
- **访客**：只能查看公开文件

可以通过API或Web界面配置用户权限。

## 云存储配置详解

### 阿里云OSS配置步骤

1. 登录阿里云控制台
2. 创建Access Key
3. 获取Access Key ID和Access Key Secret
4. 在 `.env` 文件中配置相应参数

### 百度云BOS配置步骤

1. 登录百度云控制台
2. 创建Access Key
3. 获取Access Key ID和Access Key Secret
4. 在 `.env` 文件中配置相应参数

### OneDrive配置步骤

1. 注册Microsoft开发者账户
2. 创建Azure AD应用程序
3. 获取客户端ID和客户端密钥
4. 配置回调URL
5. 在 `.env` 文件中配置相应参数

### Google Drive配置步骤

1. 注册Google开发者账户
2. 创建Google Cloud项目
3. 启用Google Drive API
4. 创建OAuth 2.0客户端ID
5. 获取客户端ID和客户端密钥
6. 配置回调URL
7. 在 `.env` 文件中配置相应参数

## 日志配置

系统支持多种日志级别：

- **DEBUG**：详细调试信息
- **INFO**：一般信息
- **WARNING**：警告信息
- **ERROR**：错误信息
- **CRITICAL**：严重错误信息

可以通过修改 `LOG_LEVEL` 环境变量来调整日志级别。

## 性能调优配置

### 数据库连接池

```env
# 数据库连接池配置
DB_MAX_CONNECTIONS=20
DB_MIN_CONNECTIONS=5
DB_IDLE_TIMEOUT=300
```

### Redis连接池

```env
# Redis连接池配置
REDIS_MAX_CONNECTIONS=20
REDIS_MIN_CONNECTIONS=5
REDIS_IDLE_TIMEOUT=300
```

### 文件处理并发

```env
# 文件处理并发配置
MAX_WORKERS=4
QUEUE_SIZE=1000
```

## 故障排除

### 常见配置问题

1. **数据库连接失败**：检查 `DATABASE_URL` 是否正确
2. **Redis连接失败**：检查 `REDIS_URL` 是否正确
3. **云存储配置错误**：验证Access Key和Secret是否正确
4. **文件上传失败**：检查 `MAX_FILE_SIZE` 和 `ALLOWED_EXTENSIONS` 配置

### 环境变量优先级

环境变量的优先级顺序（从高到低）：

1. 系统环境变量
2. `.env` 文件
3. 默认配置

---

© 2025 智能文件资源管理系统
