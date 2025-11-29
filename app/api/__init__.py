# API路由包初始化文件
from fastapi import APIRouter
from app.api import files, categories, users, cloud_storage, logs

# 创建API路由器
api_router = APIRouter()

# 包含各个模块的路由
api_router.include_router(files.router, prefix="/files", tags=["files"])
api_router.include_router(categories.router, prefix="/categories", tags=["categories"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(cloud_storage.router, prefix="/cloud-storage", tags=["cloud-storage"])
api_router.include_router(logs.router, prefix="/logs", tags=["logs"])
