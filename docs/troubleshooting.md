# 故障排除

本文档收集了智能文件资源管理系统使用过程中可能遇到的常见问题及其解决方案。

## 目录

1. [安装问题](#安装问题)
2. [启动问题](#启动问题)
3. [数据库问题](#数据库问题)
4. [云存储问题](#云存储问题)
5. [文件处理问题](#文件处理问题)
6. [性能问题](#性能问题)
7. [安全问题](#安全问题)
8. [网络问题](#网络问题)
9. [其他问题](#其他问题)

## 安装问题

### 依赖安装失败

**问题描述**: 安装Python依赖时出现错误

**可能原因**:
- 网络连接问题
- Python版本不兼容
- 缺少系统依赖

**解决方案**:
```bash
# 升级pip
python -m pip install --upgrade pip

# 清理pip缓存
pip cache purge

# 使用国内镜像源安装
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple/

# Ubuntu/Debian系统安装编译依赖
sudo apt-get update
sudo apt-get install build-essential libssl-dev libffi-dev python3-dev

# CentOS/RHEL系统安装编译依赖
sudo yum groupinstall "Development Tools"
sudo yum install openssl-devel libffi-devel python3-devel
```

### Docker构建失败

**问题描述**: Docker镜像构建过程中出现错误

**可能原因**:
- Docker版本过旧
- 网络连接问题
- Dockerfile配置错误

**解决方案**:
```bash
# 更新Docker
sudo apt-get update
sudo apt-get install docker-ce docker-ce-cli containerd.io

# 清理Docker缓存
docker system prune -a

# 使用构建参数
docker-compose build --no-cache

# 查看详细构建日志
docker-compose build --progress=plain
```

## 启动问题

### 应用无法启动

**问题描述**: 运行`python run.py`后应用无法正常启动

**可能原因**:
- 端口被占用
- 环境变量配置错误
- 数据库连接失败

**解决方案**:
```bash
# 检查端口占用
netstat -tlnp | grep :8000
# 或者
lsof -i :8000

# 杀死占用端口的进程
kill -9 <PID>

# 检查环境变量
echo $DATABASE_URL
echo $REDIS_URL

# 查看详细错误日志
python run.py --debug

# 检查配置文件
cat .env
```

### Docker容器无法启动

**问题描述**: Docker容器启动后立即退出

**可能原因**:
- 配置文件错误
- 数据库连接问题
- 权限问题

**解决方案**:
```bash
# 查看容器日志
docker-compose logs app

# 查看容器状态
docker-compose ps

# 进入容器调试
docker-compose exec app bash

# 检查容器内文件权限
docker-compose exec app ls -la /app
```

## 数据库问题

### MongoDB连接失败

**问题描述**: 应用无法连接到MongoDB数据库

**可能原因**:
- MongoDB服务未启动
- 连接字符串错误
- 认证失败
- 防火墙阻止连接

**解决方案**:
```bash
# 检查MongoDB服务状态
sudo systemctl status mongod
# 或者
docker-compose ps mongo

# 测试数据库连接
mongo mongodb://admin:password@localhost:27017/smartfilemanager

# 检查连接字符串
echo $DATABASE_URL

# 查看MongoDB日志
sudo tail -f /var/log/mongodb/mongod.log
# 或者
docker-compose logs mongo
```

### 数据库初始化失败

**问题描述**: 运行`python run.py init-db`时出现错误

**可能原因**:
- 数据库权限不足
- 数据库已存在且结构不匹配
- 网络连接问题

**解决方案**:
```bash
# 检查数据库用户权限
mongo mongodb://admin:password@localhost:27017/admin
# 在MongoDB shell中执行:
# use admin
# db.getUser("admin")

# 清理现有数据库
mongo mongodb://admin:password@localhost:27017/smartfilemanager
# 在MongoDB shell中执行:
# use smartfilemanager
# db.dropDatabase()

# 重新初始化
python run.py init-db --force
```

## 云存储问题

### 云存储配置错误

**问题描述**: 云存储同步失败或配置无法保存

**可能原因**:
- Access Key或Secret错误
- 权限不足
- 网络连接问题
- 区域配置错误

**解决方案**:
```bash
# 验证云存储配置
# 检查.env文件中的配置
cat .env | grep -E "(ALIYUN|BAIDU|ONEDRIVE|GOOGLE)"

# 测试阿里云OSS连接
ossutil ls oss://your-bucket-name

# 测试百度云BOS连接
bcecmd bos ls bos://your-bucket-name

# 检查网络连接
ping oss-cn-beijing.aliyuncs.com
```

### OAuth认证失败

**问题描述**: OneDrive或Google Drive授权失败

**可能原因**:
- 回调URL配置错误
- 应用未发布
- 权限范围不正确

**解决方案**:
```bash
# 检查回调URL配置
echo $ONEDRIVE_REDIRECT_URI
echo $GOOGLE_DRIVE_REDIRECT_URI

# 确保回调URL在应用配置中已注册
# OneDrive: Azure Portal -> 应用注册 -> 身份验证 -> 重定向URI
# Google Drive: Google Cloud Console -> APIs & Services -> Credentials

# 清除浏览器缓存和Cookie后重试
```

## 文件处理问题

### 文件扫描失败

**问题描述**: 文件无法被正确扫描或分类

**可能原因**:
- 监控目录权限不足
- 文件路径包含特殊字符
- AI分类器模型损坏
- 文件过大超出限制

**解决方案**:
```bash
# 检查监控目录权限
ls -la $HOST_WATCH_DIR

# 修改目录权限
sudo chmod -R 755 $HOST_WATCH_DIR
sudo chown -R $USER:$USER $HOST_WATCH_DIR

# 检查文件大小限制
grep MAX_FILE_SIZE .env

# 手动测试文件扫描
python run.py cli scan /path/to/test/directory --verbose
```

### 文件分类不准确

**问题描述**: AI分类结果不符合预期

**可能原因**:
- 训练数据不足
- 模型需要重新训练
- 文件特征不明显

**解决方案**:
```bash
# 查看分类日志
tail -f logs/classifier.log

# 手动重新训练模型
python run.py cli retrain-classifier

# 检查训练数据
ls -la data/training/

# 调整分类阈值
# 在配置中设置 CLASSIFICATION_THRESHOLD=0.8
```

## 性能问题

### 应用响应缓慢

**问题描述**: API响应时间过长或页面加载缓慢

**可能原因**:
- 数据库查询未优化
- 缓存未启用
- 并发连接数过多
- 系统资源不足

**解决方案**:
```bash
# 检查系统资源使用情况
top
htop

# 检查数据库慢查询
mongo mongodb://admin:password@localhost:27017/smartfilemanager
# 在MongoDB shell中执行:
# db.setProfilingLevel(2)
# 执行一些操作后:
# db.system.profile.find().sort({$natural:-1}).limit(5)

# 启用Redis缓存
grep CACHE_ENABLED .env

# 调整工作进程数
# 在docker-compose.yml中增加worker数量
```

### 内存泄漏

**问题描述**: 应用运行时间越长内存占用越高

**可能原因**:
- 数据库连接未正确关闭
- 缓存未及时清理
- 大文件处理未释放资源

**解决方案**:
```bash
# 监控内存使用
watch -n 1 'ps aux | grep python'

# 检查数据库连接池
# 在代码中确保正确关闭数据库连接

# 清理Redis缓存
redis-cli FLUSHALL

# 重启应用释放内存
docker-compose restart app
```

## 安全问题

### 认证失败

**问题描述**: 用户无法登录或JWT token无效

**可能原因**:
- SECRET_KEY配置错误
- Token过期
- 用户凭证错误

**解决方案**:
```bash
# 检查SECRET_KEY配置
grep SECRET_KEY .env

# 生成新的SECRET_KEY
python -c "import secrets; print(secrets.token_urlsafe(32))"

# 重置用户密码
python run.py cli reset-password username newpassword

# 检查JWT配置
grep JWT .env
```

### 权限不足

**问题描述**: 用户无法访问某些功能或资源

**可能原因**:
- 用户角色配置错误
- 权限分配不正确
- RBAC配置问题

**解决方案**:
```bash
# 查看用户角色
python run.py cli list-users

# 修改用户角色
python run.py cli set-role username admin

# 检查权限配置
# 在数据库中查看roles集合
mongo mongodb://admin:password@localhost:27017/smartfilemanager
# db.roles.find()
```

## 网络问题

### API访问超时

**问题描述**: 前端无法访问后端API

**可能原因**:
- CORS配置错误
- 防火墙阻止访问
- 反向代理配置问题
- SSL证书问题

**解决方案**:
```bash
# 测试API连通性
curl -v http://localhost:8000/api/v1/health/

# 检查CORS配置
# 在app/main.py中确保正确配置了CORS中间件

# 检查防火墙设置
sudo ufw status
sudo iptables -L

# 检查Nginx配置
sudo nginx -t
sudo systemctl status nginx
```

### 云存储上传失败

**问题描述**: 文件无法上传到云存储

**可能原因**:
- 网络连接不稳定
- 存储空间不足
- 上传凭证过期
- 文件大小超出限制

**解决方案**:
```bash
# 测试网络连接
ping oss-cn-beijing.aliyuncs.com

# 检查存储空间
# 登录云存储控制台查看存储使用情况

# 检查文件大小限制
grep MAX_FILE_SIZE .env

# 查看上传日志
tail -f logs/cloud_storage.log
```

## 其他问题

### 日志文件过大

**问题描述**: 日志文件占用大量磁盘空间

**解决方案**:
```bash
# 查看日志文件大小
du -sh logs/

# 清理旧日志文件
find logs/ -name "*.log" -mtime +7 -delete

# 配置日志轮转
# 在logging配置中设置 maxBytes 和 backupCount
```

### 定时任务不执行

**问题描述**: 计划任务（如定时扫描）未按预期执行

**解决方案**:
```bash
# 检查Celery worker状态
docker-compose ps celery

# 查看任务日志
docker-compose logs celery

# 手动触发任务
python run.py cli trigger-task scan-files

# 检查定时任务配置
crontab -l
```

### 邮件通知失败

**问题描述**: 系统邮件通知无法发送

**解决方案**:
```bash
# 检查邮件配置
grep -E "(SMTP|MAIL)" .env

# 测试邮件发送
python run.py cli test-email recipient@example.com

# 查看邮件日志
tail -f logs/email.log
```

## 日志分析

### 关键日志位置

```bash
# 应用日志
logs/app.log

# 错误日志
logs/error.log

# 数据库日志
logs/database.log

# 云存储日志
logs/cloud_storage.log

# AI分类器日志
logs/classifier.log

# 安全日志
logs/security.log
```

### 日志级别说明

- **DEBUG**: 详细的调试信息
- **INFO**: 一般信息
- **WARNING**: 警告信息
- **ERROR**: 错误信息
- **CRITICAL**: 严重错误信息

### 日志查看命令

```bash
# 实时查看日志
tail -f logs/app.log

# 查看最近100行日志
tail -n 100 logs/app.log

# 搜索特定关键字
grep "ERROR" logs/app.log

# 按时间过滤日志
grep "2025-01-01" logs/app.log
```

## 系统维护

### 定期维护任务

```bash
# 数据库维护
mongo mongodb://admin:password@localhost:27017/smartfilemanager
# db.repairDatabase()

# 清理临时文件
find /tmp -name "smart-file-manager-*" -mtime +1 -delete

# 备份数据库
docker-compose exec mongo mongodump --username admin --password password --db smartfilemanager --out /backup

# 更新依赖
pip list --outdated
pip install --upgrade -r requirements.txt
```

### 监控脚本

```bash
#!/bin/bash
# health_check.sh

# 检查应用健康状态
curl -f http://localhost:8000/api/v1/health/ > /dev/null 2>&1
if [ $? -ne 0 ]; then
    echo "$(date): Application health check failed" >> /var/log/health-check.log
    # 发送告警邮件或通知
fi

# 检查磁盘空间
disk_usage=$(df / | tail -1 | awk '{print $5}' | sed 's/%//')
if [ $disk_usage -gt 90 ]; then
    echo "$(date): Disk usage is ${disk_usage}%" >> /var/log/health-check.log
fi
```

## 联系支持

如果以上解决方案都无法解决问题，请通过以下方式联系技术支持：

- GitHub Issues: [项目地址](https://github.com/yourusername/smart-file-manager/issues)
- 邮箱: support@example.com
- 提供以下信息以便快速定位问题:
  - 系统环境信息
  - 错误日志片段
  - 复现步骤
  - 配置文件内容（敏感信息请脱敏）

---

© 2025 智能文件资源管理系统
