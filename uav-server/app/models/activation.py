"""
激活码模型
"""

from datetime import datetime
from typing import Optional

from beanie import Indexed
from pydantic import Field

from app.models.base import BaseDocument


class Activation(BaseDocument):
    """
    飞行激活码文档模型
    """
    
    # 6位激活码，唯一索引
    activation_code: Indexed(str, unique=True) = Field(..., description="激活码")
    
    # 飞行计划ID，唯一索引
    plan_id: Indexed(str, unique=True) = Field(..., description="飞行计划ID")
    
    # 无人机ID
    device_id: str = Field(..., description="无人机ID")
    
    # 用户ID
    user_id: Indexed(str) = Field(..., description="用户ID")
    
    # 状态: 0-未使用, 1-已使用, 2-已过期, 3-已作废
    status: int = Field(default=0, description="状态")
    
    # 有效期开始
    valid_start_time: datetime = Field(..., description="有效期开始")
    
    # 有效期结束
    valid_end_time: datetime = Field(..., description="有效期结束")
    
    # 使用时间
    use_time: Optional[datetime] = Field(default=None, description="使用时间")
    
    # 使用设备SN
    use_device_sn: Optional[str] = Field(default=None, description="使用设备SN")
    
    # 刷新次数
    refresh_count: int = Field(default=0, description="刷新次数")
    
    class Settings:
        name = "activations"
