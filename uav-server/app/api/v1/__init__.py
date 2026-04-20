"""
API V1 路由模块

汇总所有 V1 版本的 API 路由
"""

from fastapi import APIRouter

from app.api.v1 import auth
from app.api.v1.app import app_router
from app.api.v1.admin import admin_router

# 创建 V1 路由
api_router = APIRouter()

# 注册公共认证路由（无需前缀，保持兼容）
api_router.include_router(auth.router, prefix="/auth", tags=["认证"])

# 注册用户端路由（前缀 /app）
api_router.include_router(app_router, prefix="/app")

# 注册后台管理路由（前缀 /admin）
api_router.include_router(admin_router, prefix="/admin")
