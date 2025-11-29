# API参考

本文档详细介绍了智能文件资源管理系统的RESTful API接口。

## 基础信息

- **API版本**: v1
- **基础路径**: `/api/v1`
- **协议**: HTTP/HTTPS
- **数据格式**: JSON

## 认证方式

系统使用JWT Token进行认证：

1. 用户登录获取token
2. 在后续请求的Authorization头中添加Bearer Token

```http
Authorization: Bearer <your-jwt-token>
```

## 错误响应格式

所有错误响应都遵循统一格式：

```json
{
  "detail": "错误描述信息"
}
```

## 文件管理API

### 获取文件列表

```http
GET /api/v1/files/
```

**查询参数:**
- `skip`: 跳过的记录数 (默认: 0)
- `limit`: 返回记录数 (默认: 100, 最大: 1000)
- `category`: 文件分类筛选
- `extension`: 文件扩展名筛选
- `search`: 搜索关键词

**响应:**
```json
{
  "total": 100,
  "files": [
    {
      "id": "507f1f77bcf86cd799439011",
      "name": "example.pdf",
      "path": "/home/user/documents/example.pdf",
      "size": 1024000,
      "extension": "pdf",
      "category": "document",
      "created_at": "2025-01-01T12:00:00Z",
      "modified_at": "2025-01-01T12:00:00Z",
      "tags": ["important", "work"],
      "cloud_sync_status": "synced"
    }
  ]
}
```

### 获取文件详情

```http
GET /api/v1/files/{file_id}
```

**路径参数:**
- `file_id`: 文件ID

**响应:**
```json
{
  "id": "507f1f77bcf86cd799439011",
  "name": "example.pdf",
  "path": "/home/user/documents/example.pdf",
  "size": 1024000,
  "extension": "pdf",
  "category": "document",
  "created_at": "2025-01-01T12:00:00Z",
  "modified_at": "2025-01-01T12:00:00Z",
  "tags": ["important", "work"],
  "cloud_sync_status": "synced",
  "metadata": {
    "title": "Example Document",
    "author": "John Doe",
    "pages": 10
  }
}
```

### 更新文件信息

```http
PUT /api/v1/files/{file_id}
```

**路径参数:**
- `file_id`: 文件ID

**请求体:**
```json
{
  "name": "new_name.pdf",
  "tags": ["updated", "work"],
  "category": "document"
}
```

**响应:**
```json
{
  "id": "507f1f77bcf86cd799439011",
  "name": "new_name.pdf",
  "path": "/home/user/documents/new_name.pdf",
  "size": 1024000,
  "extension": "pdf",
  "category": "document",
  "created_at": "2025-01-01T12:00:00Z",
  "modified_at": "2025-01-02T12:00:00Z",
  "tags": ["updated", "work"],
  "cloud_sync_status": "pending"
}
```

### 删除文件

```http
DELETE /api/v1/files/{file_id}
```

**路径参数:**
- `file_id`: 文件ID

**响应:**
```json
{
  "message": "文件删除成功"
}
```

### 批量删除文件

```http
POST /api/v1/files/batch-delete
```

**请求体:**
```json
{
  "file_ids": ["507f1f77bcf86cd799439011", "507f1f77bcf86cd799439012"]
}
```

**响应:**
```json
{
  "message": "批量删除完成",
  "deleted_count": 2
}
```

## 分类管理API

### 获取分类列表

```http
GET /api/v1/categories/
```

**响应:**
```json
[
  {
    "id": "507f1f77bcf86cd799439011",
    "name": "文档",
    "slug": "document",
    "description": "各类文档文件",
    "file_count": 50
  }
]
```

### 创建分类

```http
POST /api/v1/categories/
```

**请求体:**
```json
{
  "name": "新分类",
  "slug": "new-category",
  "description": "新的文件分类"
}
```

**响应:**
```json
{
  "id": "507f1f77bcf86cd799439012",
  "name": "新分类",
  "slug": "new-category",
  "description": "新的文件分类",
  "file_count": 0
}
```

### 更新分类

```http
PUT /api/v1/categories/{category_id}
```

**路径参数:**
- `category_id`: 分类ID

**请求体:**
```json
{
  "name": "更新后的分类",
  "description": "更新后的描述"
}
```

**响应:**
```json
{
  "id": "507f1f77bcf86cd799439012",
  "name": "更新后的分类",
  "slug": "new-category",
  "description": "更新后的描述",
  "file_count": 0
}
```

### 删除分类

```http
DELETE /api/v1/categories/{category_id}
```

**路径参数:**
- `category_id`: 分类ID

**响应:**
```json
{
  "message": "分类删除成功"
}
```

## 用户管理API

### 用户注册

```http
POST /api/v1/users/register
```

**请求体:**
```json
{
  "username": "newuser",
  "email": "user@example.com",
  "password": "securepassword"
}
```

**响应:**
```json
{
  "id": "507f1f77bcf86cd799439013",
  "username": "newuser",
  "email": "user@example.com",
  "created_at": "2025-01-01T12:00:00Z"
}
```

### 用户登录

```http
POST /api/v1/users/login
```

**请求体:**
```json
{
  "username": "newuser",
  "password": "securepassword"
}
```

**响应:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### 获取当前用户信息

```http
GET /api/v1/users/me
```

**响应:**
```json
{
  "id": "507f1f77bcf86cd799439013",
  "username": "newuser",
  "email": "user@example.com",
  "created_at": "2025-01-01T12:00:00Z",
  "role": "user"
}
```

### 更新用户信息

```http
PUT /api/v1/users/me
```

**请求体:**
```json
{
  "email": "newemail@example.com"
}
```

**响应:**
```json
{
  "id": "507f1f77bcf86cd799439013",
  "username": "newuser",
  "email": "newemail@example.com",
  "created_at": "2025-01-01T12:00:00Z",
  "role": "user"
}
```

## 云存储API

### 获取云存储配置列表

```http
GET /api/v1/cloud-storage/
```

**响应:**
```json
[
  {
    "id": "507f1f77bcf86cd799439014",
    "provider": "aliyun",
    "name": "阿里云OSS",
    "bucket": "my-bucket",
    "region": "oss-cn-beijing",
    "status": "active"
  }
]
```

### 创建云存储配置

```http
POST /api/v1/cloud-storage/
```

**请求体:**
```json
{
  "provider": "aliyun",
  "name": "阿里云OSS",
  "bucket": "my-bucket",
  "region": "oss-cn-beijing",
  "access_key_id": "LTAI************",
  "access_key_secret": "**************************"
}
```

**响应:**
```json
{
  "id": "507f1f77bcf86cd799439015",
  "provider": "aliyun",
  "name": "阿里云OSS",
  "bucket": "my-bucket",
  "region": "oss-cn-beijing",
  "status": "active"
}
```

### 触发云同步

```http
POST /api/v1/cloud-storage/sync
```

**响应:**
```json
{
  "message": "同步任务已启动",
  "task_id": "507f1f77bcf86cd799439016"
}
```

### 获取同步状态

```http
GET /api/v1/cloud-storage/sync-status/{task_id}
```

**路径参数:**
- `task_id`: 同步任务ID

**响应:**
```json
{
  "task_id": "507f1f77bcf86cd799439016",
  "status": "completed",
  "processed_files": 100,
  "total_files": 100,
  "errors": 0
}
```

## 日志管理API

### 获取日志列表

```http
GET /api/v1/logs/
```

**查询参数:**
- `skip`: 跳过的记录数 (默认: 0)
- `limit`: 返回记录数 (默认: 100)
- `level`: 日志级别筛选 (DEBUG, INFO, WARNING, ERROR)
- `start_date`: 开始日期
- `end_date`: 结束日期

**响应:**
```json
{
  "total": 1000,
  "logs": [
    {
      "id": "507f1f77bcf86cd799439017",
      "timestamp": "2025-01-01T12:00:00Z",
      "level": "INFO",
      "message": "文件扫描完成",
      "module": "file_scanner",
      "user_id": "507f1f77bcf86cd799439013"
    }
  ]
}
```

## 统计信息API

### 获取系统统计信息

```http
GET /api/v1/stats/
```

**响应:**
```json
{
  "total_files": 1000,
  "total_size": 1073741824,
  "by_category": {
    "document": 300,
    "image": 400,
    "video": 200,
    "audio": 100
  },
  "by_extension": {
    "pdf": 150,
    "jpg": 200,
    "mp4": 150,
    "docx": 100
  },
  "cloud_sync_status": {
    "synced": 800,
    "pending": 150,
    "failed": 50
  }
}
```

## 系统健康检查API

### 健康检查

```http
GET /api/v1/health/
```

**响应:**
```json
{
  "status": "healthy",
  "timestamp": "2025-01-01T12:00:00Z",
  "components": {
    "database": "healthy",
    "redis": "healthy",
    "cloud_storage": "healthy"
  }
}
```

## 限流和配额

系统对API调用进行限流：

- **匿名用户**: 每分钟10次请求
- **认证用户**: 每分钟100次请求
- **管理员**: 每分钟1000次请求

超过限流阈值将返回429状态码。

## 响应状态码

| 状态码 | 描述 |
|--------|------|
| 200 | 请求成功 |
| 201 | 创建成功 |
| 204 | 删除成功 |
| 400 | 请求参数错误 |
| 401 | 未认证 |
| 403 | 权限不足 |
| 404 | 资源不存在 |
| 422 | 请求体验证失败 |
| 429 | 请求过于频繁 |
| 500 | 服务器内部错误 |

---

© 2025 智能文件资源管理系统
