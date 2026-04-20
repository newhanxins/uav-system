"""
认证相关 Schema

包含注册、登录、Token等认证相关的数据模型
"""

from typing import Optional

from pydantic import BaseModel, Field, field_validator


class SendSmsRequest(BaseModel):
    """
    发送短信验证码请求
    
    Attributes:
        phone: 手机号
        biz_type: 业务类型 (REGISTER/LOGIN/RESET_PASSWORD)
    """
    
    phone: str = Field(
        ...,
        min_length=11,
        max_length=11,
        description="手机号"
    )
    biz_type: str = Field(
        ...,
        description="业务类型: REGISTER/LOGIN/RESET_PASSWORD"
    )
    
    @field_validator("phone")
    @classmethod
    def validate_phone(cls, v: str) -> str:
        """验证手机号格式"""
        if not v.isdigit():
            raise ValueError("手机号必须是数字")
        if not v.startswith("1"):
            raise ValueError("手机号格式错误")
        return v
    
    @field_validator("biz_type")
    @classmethod
    def validate_biz_type(cls, v: str) -> str:
        """验证业务类型"""
        allowed = ["REGISTER", "LOGIN", "RESET_PASSWORD"]
        if v not in allowed:
            raise ValueError(f"业务类型必须是其中之一: {allowed}")
        return v


class RegisterRequest(BaseModel):
    """
    注册请求
    
    Attributes:
        phone: 手机号
        verify_code: 短信验证码
        password: 密码 (可选)
    """
    
    phone: str = Field(
        ...,
        min_length=11,
        max_length=11,
        description="手机号"
    )
    verify_code: str = Field(
        ...,
        min_length=4,
        max_length=6,
        description="短信验证码"
    )
    password: Optional[str] = Field(
        default=None,
        min_length=6,
        max_length=32,
        description="密码"
    )
    
    @field_validator("phone")
    @classmethod
    def validate_phone(cls, v: str) -> str:
        """验证手机号格式"""
        if not v.isdigit():
            raise ValueError("手机号必须是数字")
        return v


class LoginRequest(BaseModel):
    """
    登录请求
    
    Attributes:
        phone: 手机号
        verify_code: 短信验证码 (与password二选一)
        password: 密码 (与verify_code二选一)
    """
    
    phone: str = Field(
        ...,
        min_length=11,
        max_length=11,
        description="手机号"
    )
    verify_code: Optional[str] = Field(
        default=None,
        min_length=4,
        max_length=6,
        description="短信验证码"
    )
    password: Optional[str] = Field(
        default=None,
        description="密码"
    )
    
    @field_validator("phone")
    @classmethod
    def validate_phone(cls, v: str) -> str:
        """验证手机号格式"""
        if not v.isdigit():
            raise ValueError("手机号必须是数字")
        return v


class TokenResponse(BaseModel):
    """
    Token 响应
    
    Attributes:
        user_id: 用户ID
        user_no: 用户编号
        access_token: Access Token
        refresh_token: Refresh Token
        expires_in: 过期时间(秒)
    """
    
    user_id: str = Field(..., description="用户ID")
    user_no: str = Field(..., description="用户编号")
    access_token: str = Field(..., description="Access Token")
    refresh_token: str = Field(..., description="Refresh Token")
    expires_in: int = Field(..., description="过期时间(秒)")


class RefreshTokenRequest(BaseModel):
    """
    刷新 Token 请求
    
    Attributes:
        refresh_token: Refresh Token
    """
    
    refresh_token: str = Field(..., description="Refresh Token")


class PasswordResetRequest(BaseModel):
    """
    密码重置请求
    
    Attributes:
        phone: 手机号
        verify_code: 短信验证码
        new_password: 新密码
    """
    
    phone: str = Field(..., description="手机号")
    verify_code: str = Field(..., description="短信验证码")
    new_password: str = Field(
        ...,
        min_length=6,
        max_length=32,
        description="新密码"
    )
