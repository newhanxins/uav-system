"""
后台管理 API 模块

提供后台管理使用的所有接口，需要管理员登录Token
"""

from fastapi import APIRouter

from app.api.v1.admin import auth, user, device, flight, statistics

# 创建后台管理路由
admin_router = APIRouter()

# 注册各模块路由
admin_router.include_router(auth.router, prefix="/auth", tags=["后台-认证"])
admin_router.include_router(user.router, prefix="/user", tags=["后台-用户"])
admin_router.include_router(device.router, prefix="/device", tags=["后台-设备"])
admin_router.include_router(flight.router, prefix="/flight", tags=["后台-飞行计划"])
admin_router.include_router(statistics.router, prefix="/statistics", tags=["后台-统计"])
