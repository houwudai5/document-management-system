from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.database import connect_to_mongo, close_mongo_connection
from app.api import files, categories, users, cloud_storage, logs
import logging

# 配置日志
logging.basicConfig(level=getattr(logging, settings.LOG_LEVEL))
logger = logging.getLogger(__name__)

# 创建FastAPI应用实例
app = FastAPI(
    title=settings.PROJECT_NAME,
    description=settings.PROJECT_DESCRIPTION,
    version=settings.PROJECT_VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# 添加CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 在生产环境中应该限制具体的域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 包含API路由
app.include_router(files.router, prefix="/api/v1/files", tags=["files"])
app.include_router(categories.router, prefix="/api/v1/categories", tags=["categories"])
app.include_router(users.router, prefix="/api/v1/users", tags=["users"])
app.include_router(cloud_storage.router, prefix="/api/v1/cloud-storage", tags=["cloud-storage"])
app.include_router(logs.router, prefix="/api/v1/logs", tags=["logs"])

# 应用生命周期事件
@app.on_event("startup")
async def startup_event():
    """应用启动时执行"""
    logger.info("正在启动应用...")
    await connect_to_mongo()
    logger.info("应用启动完成")

@app.on_event("shutdown")
async def shutdown_event():
    """应用关闭时执行"""
    logger.info("正在关闭应用...")
    await close_mongo_connection()
    logger.info("应用关闭完成")

# 健康检查端点
@app.get("/health")
async def health_check():
    """健康检查端点"""
    return {"status": "healthy", "message": "智能文件资源管理系统运行正常"}

@app.get("/")
async def root():
    """根路径"""
    return {"message": "欢迎使用智能文件资源管理系统", "version": settings.PROJECT_VERSION}

@app.get("/info")
async def get_info():
    """获取系统信息"""
    return {
        "name": settings.PROJECT_NAME,
        "version": settings.PROJECT_VERSION,
        "description": settings.PROJECT_DESCRIPTION
    }

# 命令行接口
@app.get("/cli")
async def cli_interface():
    """命令行接口说明"""
    return {
        "message": "请使用命令行工具访问CLI功能",
        "usage": "python -m app.cli --help"
    }

if __name__ == "__main__":
    import uvicorn
    import sys
    import os
    
    # 检查是否是CLI模式
    if len(sys.argv) > 1 and sys.argv[1] == "cli":
        # 运行CLI模式
        from app.cli import main as cli_main
        sys.argv.pop(0)  # 移除脚本名称
        cli_main()
    else:
        # 运行Web服务器模式
        uvicorn.run(app, host="0.0.0.0", port=8000, log_level=settings.LOG_LEVEL.lower())
