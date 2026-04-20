"""
用户端认证模块 API

提供用户注册、登录、Token刷新等接口
"""

from datetime import datetime
from typing import Optional

from fastapi import APIRouter, HTTPException, status

from app.config import settings
from app.core.security import (
    verify_password,
    get_password_hash,
    create_access_token,
    create_refresh_token,
    decode_token,
    generate_sms_code,
    generate_unique_id,
)
from app.models import User
from app.schemas.auth import (
    SendSmsRequest,
    RegisterRequest,
    LoginRequest,
    TokenResponse,
    RefreshTokenRequest,
)
from app.schemas.base import ResponseModel

router = APIRouter()


@router.post("/sms/send", response_model=ResponseModel)
async def send_sms_code(request: SendSmsRequest):
    """
    发送短信验证码

    向指定手机号发送短信验证码，用于注册、登录、密码重置等场景

    Args:
        request: 包含手机号和业务类型的请求体

    Returns:
        发送结果，包含过期时间

    示例:
        ```json
        {
            "phone": "13800138000",
            "bizType": "REGISTER"
        }
        ```
    """
    # TODO: 实现真实的短信发送逻辑
    code = generate_sms_code()

    return ResponseModel(
        code=200,
        message="验证码发送成功",
        data={
            "expireSeconds": settings.SMS_CODE_EXPIRE_MINUTES * 60
        }
    )


@router.post("/register", response_model=ResponseModel[TokenResponse])
async def register(request: RegisterRequest):
    """
    用户注册

    使用手机号和验证码注册新用户

    Args:
        request: 包含手机号、验证码和密码的请求体

    Returns:
        注册成功后的用户信息和 Token

    示例:
        ```json
        {
            "phone": "13800138000",
            "verifyCode": "123456",
            "password": "password123"
        }
        ```
    """
    # 检查手机号是否已存在
    existing_user = await User.get_by_phone(request.phone)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="手机号已注册"
        )

    # TODO: 验证短信验证码

    # 创建新用户
    user = User(
        user_no=generate_unique_id("U"),
        phone=request.phone,
        password=get_password_hash(request.password) if request.password else None,
        status=1,
    )
    await user.insert()

    # 生成 Token
    access_token = create_access_token(subject=str(user.id))
    refresh_token = create_refresh_token(subject=str(user.id))

    print(f"[AUTH] 用户注册: {user.phone}")

    return ResponseModel(
        code=200,
        message="注册成功",
        data=TokenResponse(
            user_id=str(user.id),
            user_no=user.user_no,
            access_token=access_token,
            refresh_token=refresh_token,
            expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60
        )
    )


@router.post("/login", response_model=ResponseModel[TokenResponse])
async def login(request: LoginRequest):
    """
    用户登录

    支持验证码登录和密码登录两种方式
    - 调试账号: 13800138000 / debug123（自动创建，用于开发测试）

    Args:
        request: 包含手机号和验证码或密码的请求体

    Returns:
        登录成功后的用户信息和 Token

    示例:
        验证码登录:
        ```json
        {
            "phone": "13800138000",
            "verifyCode": "123456"
        }
        ```

        密码登录:
        ```json
        {
            "phone": "13800138000",
            "password": "password123"
        }
        ```
    """
    # 调试账号特殊处理：自动创建
    DEBUG_PHONE = "13800138000"
    DEBUG_PASSWORD = "debug123"

    user = await User.get_by_phone(request.phone)

    # 调试账号自动创建逻辑
    if request.phone == DEBUG_PHONE and not user:
        print(f"[DEBUG] 自动创建调试账号: {DEBUG_PHONE}")
        user = User(
            user_no=generate_unique_id("U"),
            phone=DEBUG_PHONE,
            password=get_password_hash(DEBUG_PASSWORD),
            nickname="调试用户",
            status=1,
        )
        await user.insert()
        print(f"[DEBUG] 调试账号创建成功: {user.user_no}")

    # 查找用户
    if not user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="手机号未注册"
        )

    # 验证登录方式
    if request.verify_code:
        # 验证码登录
        # TODO: 验证短信验证码
        pass
    elif request.password:
        # 密码登录
        if not user.password:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="未设置密码，请使用验证码登录"
            )
        if not verify_password(request.password, user.password):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="密码错误"
            )
    else:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="请提供验证码或密码"
        )

    # 检查用户状态
    if user.status != 1:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="账号已被禁用"
        )

    # 更新登录信息
    await user.update_login_info("127.0.0.1")

    # 生成 Token
    access_token = create_access_token(subject=str(user.id))
    refresh_token = create_refresh_token(subject=str(user.id))

    print(f"[AUTH] 用户登录: {user.phone}")

    return ResponseModel(
        code=200,
        message="登录成功",
        data=TokenResponse(
            user_id=str(user.id),
            user_no=user.user_no,
            access_token=access_token,
            refresh_token=refresh_token,
            expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60
        )
    )


@router.post("/refresh", response_model=ResponseModel)
async def refresh_token(request: RefreshTokenRequest):
    """
    刷新 Access Token

    使用 Refresh Token 获取新的 Access Token

    Args:
        request: 包含 Refresh Token 的请求体

    Returns:
        新的 Access Token

    示例:
        ```json
        {
            "refreshToken": "eyJhbGciOiJIUzI1NiIs..."
        }
        ```
    """
    # 解码 Refresh Token
    payload = decode_token(request.refresh_token)
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token 无效或已过期"
        )

    # 检查 Token 类型
    if payload.get("type") != "refresh":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token 类型错误"
        )

    # 获取用户ID
    user_id = payload.get("sub")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token 无效"
        )

    # 检查用户是否存在
    user = await User.get(user_id)
    if not user or user.deleted:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户不存在"
        )

    # 生成新的 Access Token
    access_token = create_access_token(subject=user_id)

    return ResponseModel(
        code=200,
        message="刷新成功",
        data={
            "access_token": access_token,
            "expires_in": settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60
        }
    )
