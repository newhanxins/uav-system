"""
用户端 API 模块

提供用户端使用的所有接口
"""

from fastapi import APIRouter

from app.api.v1.app import auth, user, device, flight

# 创建用户端路由
app_router = APIRouter()

# 注册用户端认证路由
app_router.include_router(auth.router, prefix="/auth", tags=["用户端-认证"])

# 注册用户端业务路由
app_router.include_router(user.router, prefix="/user", tags=["用户端-用户"])
app_router.include_router(device.router, prefix="/device", tags=["用户端-设备"])
app_router.include_router(flight.router, prefix="/flight", tags=["用户端-飞行计划"])
