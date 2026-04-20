"""
管理员模型
"""

from datetime import datetime
from typing import Optional

from beanie import Indexed
from pydantic import Field

from app.models.base import BaseDocument


class AdminUser(BaseDocument):
    """
    管理员文档模型
    """
    
    # 用户名，唯一索引
    username: Indexed(str, unique=True) = Field(..., description="用户名")
    
    # 密码哈希
    password: str = Field(..., description="密码哈希")
    
    # 真实姓名
    real_name: Optional[str] = Field(default=None, description="真实姓名")
    
    # 手机号
    phone: Optional[str] = Field(default=None, description="手机号")
    
    # 邮箱
    email: Optional[str] = Field(default=None, description="邮箱")
    
    # 角色ID
    role_id: str = Field(..., description="角色ID")
    
    # 状态: 0-禁用, 1-正常
    status: int = Field(default=1, description="状态")
    
    # 最后登录时间
    last_login_time: Optional[datetime] = Field(default=None, description="最后登录时间")
    
    class Settings:
        name = "admin_users"
