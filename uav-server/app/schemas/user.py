"""
用户相关 Schema

包含用户信息、实名认证等数据模型
"""

from typing import Optional
from datetime import datetime

from pydantic import BaseModel, Field


class UserInfoResponse(BaseModel):
    """
    用户信息响应
    
    Attributes:
        user_id: 用户ID
        user_no: 用户编号
        phone: 手机号(脱敏)
        nickname: 昵称
        avatar: 头像URL
        user_type: 用户类型
        real_name_status: 实名认证状态
    """
    
    user_id: str = Field(..., description="用户ID")
    user_no: str = Field(..., description="用户编号")
    phone: str = Field(..., description="手机号(脱敏)")
    nickname: Optional[str] = Field(None, description="昵称")
    avatar: Optional[str] = Field(None, description="头像URL")
    user_type: int = Field(..., description="用户类型: 1-个人, 2-企业")
    real_name_status: int = Field(..., description="实名认证状态")


class RealnameSubmitRequest(BaseModel):
    """
    实名认证提交请求
    
    Attributes:
        real_name: 真实姓名
        id_card: 身份证号
    """
    
    real_name: str = Field(
        ...,
        min_length=2,
        max_length=50,
        description="真实姓名"
    )
    id_card: str = Field(
        ...,
        min_length=18,
        max_length=18,
        description="身份证号"
    )


class RealnameStatusResponse(BaseModel):
    """
    实名认证状态响应
    
    Attributes:
        auth_status: 认证状态
        real_name: 真实姓名
        id_card: 身份证号(脱敏)
        auth_time: 认证时间
    """
    
    auth_status: int = Field(..., description="认证状态")
    real_name: Optional[str] = Field(None, description="真实姓名")
    id_card: Optional[str] = Field(None, description="身份证号(脱敏)")
    auth_time: Optional[datetime] = Field(None, description="认证时间")


class UserUpdateRequest(BaseModel):
    """
    用户信息更新请求
    
    Attributes:
        nickname: 昵称
        avatar: 头像URL
    """
    
    nickname: Optional[str] = Field(
        None,
        max_length=50,
        description="昵称"
    )
    avatar: Optional[str] = Field(
        None,
        description="头像URL"
    )


class PasswordChangeRequest(BaseModel):
    """
    密码修改请求
    
    Attributes:
        old_password: 旧密码
        new_password: 新密码
    """
    
    old_password: str = Field(..., description="旧密码")
    new_password: str = Field(
        ...,
        min_length=6,
        max_length=32,
        description="新密码"
    )
