"""
禁飞区/限飞区模型
"""

from datetime import datetime
from typing import Optional

from pydantic import Field

from app.models.base import BaseDocument


class FlyZone(BaseDocument):
    """
    禁飞区/限飞区文档模型
    """
    
    # 区域名称
    zone_name: str = Field(..., description="区域名称")
    
    # 区域类型: 1-禁飞区, 2-限飞区, 3-警示区
    zone_type: int = Field(..., description="区域类型")
    
    # 形状: 1-圆形, 2-多边形
    zone_shape: int = Field(..., description="形状")
    
    # 中心点 (GeoJSON Point)，圆形区域使用
    center: Optional[dict] = Field(default=None, description="中心点")
    
    # 半径(m)，圆形区域使用
    radius: Optional[int] = Field(default=None, description="半径(m)")
    
    # 多边形 (GeoJSON Polygon)
    polygon: Optional[dict] = Field(default=None, description="多边形")
    
    # 限高(m)，限飞区使用
    max_height: Optional[int] = Field(default=None, description="限高(m)")
    
    # 生效时段开始
    effective_time: Optional[str] = Field(default="00:00", description="生效时段开始")
    
    # 生效时段结束
    expire_time: Optional[str] = Field(default="23:59", description="生效时段结束")
    
    # 是否永久
    is_permanent: bool = Field(default=True, description="是否永久")
    
    # 开始日期
    start_date: Optional[datetime] = Field(default=None, description="开始日期")
    
    # 结束日期
    end_date: Optional[datetime] = Field(default=None, description="结束日期")
    
    # 状态
    status: int = Field(default=1, description="状态")
    
    class Settings:
        name = "fly_zones"
