"""
用户实名认证模型
"""

from datetime import datetime
from typing import Optional

from beanie import Indexed
from pydantic import Field

from app.models.base import BaseDocument


class UserRealname(BaseDocument):
    """
    用户实名认证文档模型
    
    存储用户实名认证信息
    """
    
    # 用户ID，唯一索引
    user_id: Indexed(str, unique=True) = Field(..., description="用户ID")
    
    # 真实姓名
    real_name: str = Field(..., description="真实姓名")
    
    # 身份证号（加密存储）
    id_card: str = Field(..., description="身份证号（加密）")
    
    # 身份证号哈希（用于查重）
    id_card_hash: str = Field(..., description="身份证号哈希")
    
    # 认证状态: 0-未认证, 1-认证中, 2-已通过, 3-已拒绝
    auth_status: int = Field(default=0, description="认证状态")
    
    # 认证通过时间
    auth_time: Optional[datetime] = Field(default=None, description="认证通过时间")
    
    # 拒绝原因
    reject_reason: Optional[str] = Field(default=None, description="拒绝原因")
    
    # 身份证正面照
    id_card_front: Optional[str] = Field(default=None, description="身份证正面照URL")
    
    # 身份证背面照
    id_card_back: Optional[str] = Field(default=None, description="身份证背面照URL")
    
    # 人脸识别流水号
    face_recognition_id: Optional[str] = Field(default=None, description="人脸识别流水号")
    
    class Settings:
        name = "user_realnames"
