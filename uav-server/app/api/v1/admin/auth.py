"""
后台认证模块 API

提供管理员登录等认证接口
"""

from datetime import datetime
from fastapi import APIRouter, HTTPException, status

from app.config import settings
from app.models import Admin
from app.schemas.base import ResponseModel
from app.core.security import verify_password, create_access_token, create_refresh_token

router = APIRouter()


@router.post("/login", response_model=ResponseModel)
async def admin_login(data: dict):
    """
    管理员登录

    管理员使用用户名和密码登录后台管理系统

    Args:
        data: 包含用户名、密码和验证码

    Returns:
        登录成功返回管理员信息和Token

    示例:
        ```json
        {
            "username": "admin",
            "password": "admin123",
            "captcha": "1234"
        }
        ```
    """
    username = data.get("username")
    password = data.get("password")
    captcha = data.get("captcha")

    if not username or not password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="请提供用户名和密码"
        )

    # TODO: 验证码校验

    # 查找管理员
    admin = await Admin.find_one({"username": username, "status": 1})
    if not admin:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="用户名或密码错误"
        )

    # 验证密码
    if not verify_password(password, admin.password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="用户名或密码错误"
        )

    # 更新登录信息
    admin.last_login_time = datetime.utcnow()
    admin.login_count += 1
    await admin.save()

    # 生成Token
    access_token = create_access_token(subject=str(admin.id), token_type="admin")
    refresh_token = create_refresh_token(subject=str(admin.id), token_type="admin")

    print(f"[ADMIN] 管理员登录: {admin.username}")

    return ResponseModel(
        code=200,
        message="登录成功",
        data={
            "adminId": str(admin.id),
            "username": admin.username,
            "nickname": admin.nickname,
            "role": admin.role,
            "accessToken": access_token,
            "refreshToken": refresh_token,
            "expiresIn": settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60
        }
    )
