"""
无人机设备模型
"""

from datetime import datetime
from typing import Optional

from beanie import Indexed
from pydantic import Field

from app.models.base import BaseDocument


class Device(BaseDocument):
    """
    无人机设备文档模型
    """
    
    # 设备编号，唯一索引
    device_no: Indexed(str, unique=True) = Field(..., description="设备编号")
    
    # 所属用户ID
    user_id: Indexed(str) = Field(..., description="所属用户ID")
    
    # 设备SN码，唯一索引
    sn_code: Indexed(str, unique=True) = Field(..., description="设备SN码")
    
    # 产品型号
    product_model: str = Field(..., description="产品型号")
    
    # 产品名称
    product_name: Optional[str] = Field(default=None, description="产品名称")
    
    # 制造商
    manufacturer: Optional[str] = Field(default=None, description="制造商")
    
    # 重量(kg)
    weight: Optional[float] = Field(default=None, description="重量(kg)")
    
    # 无人机类型: 1-微型, 2-轻型, 3-小型, 4-中型, 5-大型
    uav_type: int = Field(..., description="无人机类型")
    
    # 无人机类别: 1-多旋翼, 2-固定翼, 3-直升机, 4-其他
    uav_category: int = Field(..., description="无人机类别")
    
    # 最大飞行高度(m)
    max_flight_height: int = Field(default=120, description="最大飞行高度(m)")
    
    # 最大飞行速度(m/s)
    max_flight_speed: Optional[float] = Field(default=None, description="最大飞行速度(m/s)")
    
    # 实名登记号
    registration_no: Optional[str] = Field(default=None, description="实名登记号")
    
    # 登记状态: 0-未登记, 1-已登记
    registration_status: int = Field(default=0, description="登记状态")
    
    # 登记日期
    registration_date: Optional[datetime] = Field(default=None, description="登记日期")
    
    # 登记证书URL
    registration_cert: Optional[str] = Field(default=None, description="登记证书URL")
    
    # 购买日期
    purchase_date: Optional[datetime] = Field(default=None, description="购买日期")
    
    # 状态: 0-禁用, 1-正常, 2-报废
    status: int = Field(default=1, description="状态")
    
    # 备注
    remark: Optional[str] = Field(default=None, description="备注")
    
    class Settings:
        name = "devices"
