"""
用户模型模块

定义用户集合的文档模型，包含用户基础信息
"""

from datetime import datetime
from typing import Optional

from beanie import Indexed
from pydantic import Field

from app.models.base import BaseDocument


class User(BaseDocument):
    """
    用户文档模型
    
    存储用户基础信息，包括手机号、密码、状态等
    
    Attributes:
        user_no: 用户编号，唯一标识
        phone: 手机号，唯一
        password: 密码哈希
        nickname: 昵称
        avatar: 头像URL
        user_type: 用户类型 (1-个人, 2-企业)
        status: 状态 (0-禁用, 1-正常)
        real_name_status: 实名认证状态
        last_login_time: 最后登录时间
        last_login_ip: 最后登录IP
    
    示例:
        >>> user = User(
        ...     user_no="U202404170001",
        ...     phone="13800138000",
        ...     password="$2b$12$...",
        ...     nickname="飞手001"
        ... )
        >>> await user.insert()
    """
    
    # 用户编号，唯一索引
    user_no: Indexed(str, unique=True) = Field(
        ...,
        description="用户编号"
    )
    
    # 手机号，唯一索引，用于登录
    phone: Indexed(str, unique=True) = Field(
        ...,
        description="手机号"
    )
    
    # 密码哈希，BCrypt加密
    password: Optional[str] = Field(
        default=None,
        description="密码哈希"
    )
    
    # 昵称
    nickname: Optional[str] = Field(
        default=None,
        description="昵称"
    )
    
    # 头像URL
    avatar: Optional[str] = Field(
        default=None,
        description="头像URL"
    )
    
    # 用户类型: 1-个人, 2-企业
    user_type: int = Field(
        default=1,
        description="用户类型: 1-个人, 2-企业"
    )
    
    # 状态: 0-禁用, 1-正常
    status: int = Field(
        default=1,
        description="状态: 0-禁用, 1-正常"
    )
    
    # 注册来源: 1-H5, 2-Web
    register_source: int = Field(
        default=1,
        description="注册来源: 1-H5, 2-Web"
    )
    
    # 实名认证状态: 0-未认证, 1-认证中, 2-已通过, 3-已拒绝
    real_name_status: int = Field(
        default=0,
        description="实名认证状态"
    )
    
    # 最后登录时间
    last_login_time: Optional[datetime] = Field(
        default=None,
        description="最后登录时间"
    )
    
    # 最后登录IP
    last_login_ip: Optional[str] = Field(
        default=None,
        description="最后登录IP"
    )
    
    class Settings:
        """Beanie 配置"""
        name = "users"  # 集合名称
        
    class Config:
        """Pydantic 配置"""
        json_schema_extra = {
            "example": {
                "user_no": "U202404170001",
                "phone": "13800138000",
                "nickname": "飞手001",
                "user_type": 1,
                "status": 1,
                "real_name_status": 2
            }
        }
    
    @classmethod
    async def get_by_phone(cls, phone: str) -> Optional["User"]:
        """
        根据手机号获取用户
        
        Args:
            phone: 手机号
            
        Returns:
            Optional[User]: 用户对象，不存在返回 None
        """
        return await cls.find_one({"phone": phone, "deleted": False})
    
    @classmethod
    async def get_by_user_no(cls, user_no: str) -> Optional["User"]:
        """
        根据用户编号获取用户
        
        Args:
            user_no: 用户编号
            
        Returns:
            Optional[User]: 用户对象，不存在返回 None
        """
        return await cls.find_one({"user_no": user_no, "deleted": False})
    
    @classmethod
    async def phone_exists(cls, phone: str) -> bool:
        """
        检查手机号是否已存在
        
        Args:
            phone: 手机号
            
        Returns:
            bool: 存在返回 True
        """
        count = await cls.find({"phone": phone, "deleted": False}).count()
        return count > 0
    
    async def update_login_info(self, ip: str) -> None:
        """
        更新登录信息
        
        Args:
            ip: 登录IP地址
        """
        self.last_login_time = datetime.utcnow()
        self.last_login_ip = ip
        await self.save()
