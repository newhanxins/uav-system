"""
飞行计划模型
"""

from datetime import datetime
from typing import Optional, List

from beanie import Indexed
from pydantic import Field

from app.models.base import BaseDocument


class Attachment(BaseDocument):
    """附件嵌入文档"""
    file_name: str = Field(..., description="文件名")
    file_url: str = Field(..., description="文件URL")
    file_type: str = Field(..., description="文件类型")
    file_size: int = Field(..., description="文件大小(字节)")
    upload_time: datetime = Field(default_factory=datetime.utcnow, description="上传时间")


class AuditLogEmbed(BaseDocument):
    """审计日志嵌入文档"""
    from_status: int = Field(..., description="原状态")
    to_status: int = Field(..., description="目标状态")
    operator_type: int = Field(..., description="操作人类型: 1-用户, 2-系统, 3-管理员")
    operator_name: str = Field(..., description="操作人名称")
    remark: Optional[str] = Field(default=None, description="备注")
    create_time: datetime = Field(default_factory=datetime.utcnow, description="操作时间")


class FlightPlan(BaseDocument):
    """
    飞行计划文档模型
    """
    
    # 计划编号，唯一索引
    plan_no: Indexed(str, unique=True) = Field(..., description="计划编号")
    
    # 申请人ID
    user_id: Indexed(str) = Field(..., description="申请人ID")
    
    # 无人机ID
    device_id: Indexed(str) = Field(..., description="无人机ID")
    
    # 计划状态: 0-草稿, 1-待审核, 2-审核通过, 3-审核拒绝, 4-已取消, 5-已过期, 6-飞行中, 7-已完成
    plan_status: int = Field(default=0, description="计划状态")
    
    # UOM申请编号
    uom_apply_no: Optional[str] = Field(default=None, description="UOM申请编号")
    
    # UOM状态
    uom_status: Optional[int] = Field(default=None, description="UOM状态")
    
    # 飞行目的
    flight_purpose: str = Field(..., description="飞行目的")
    
    # 飞行类型: 1-测试, 2-作业, 3-培训, 4-娱乐, 5-其他
    flight_type: int = Field(..., description="飞行类型")
    
    # 计划开始时间
    start_time: datetime = Field(..., description="计划开始时间")
    
    # 计划结束时间
    end_time: datetime = Field(..., description="计划结束时间")
    
    # 最大飞行高度(m)
    max_height: int = Field(..., description="最大飞行高度(m)")
    
    # 飞行速度(m/s)
    flight_speed: Optional[float] = Field(default=None, description="飞行速度(m/s)")
    
    # 飞手人数
    pilot_count: int = Field(default=1, description="飞手人数")
    
    # 是否视距内飞行
    is_vlos: bool = Field(default=True, description="是否视距内飞行")
    
    # 飞行区域 (GeoJSON Polygon)
    flight_area: dict = Field(..., description="飞行区域(GeoJSON)")
    
    # 中心点 (GeoJSON Point)
    center: dict = Field(..., description="中心点(GeoJSON)")
    
    # 区域半径(m)，圆形区域时使用
    area_radius: Optional[int] = Field(default=None, description="区域半径(m)")
    
    # 区域面积(平方米)
    area_size: Optional[float] = Field(default=None, description="区域面积(平方米)")
    
    # 飞行地址描述
    address: Optional[str] = Field(default=None, description="飞行地址描述")
    
    # 提交时间
    submit_time: Optional[datetime] = Field(default=None, description="提交时间")
    
    # 审核时间
    audit_time: Optional[datetime] = Field(default=None, description="审核时间")
    
    # 审核人ID
    auditor_id: Optional[str] = Field(default=None, description="审核人ID")
    
    # 审核备注
    audit_remark: Optional[str] = Field(default=None, description="审核备注")
    
    # 取消时间
    cancel_time: Optional[datetime] = Field(default=None, description="取消时间")
    
    # 取消原因
    cancel_reason: Optional[str] = Field(default=None, description="取消原因")
    
    # 附件列表
    attachments: List[dict] = Field(default_factory=list, description="附件列表")
    
    # 审计日志
    audit_logs: List[dict] = Field(default_factory=list, description="审计日志")
    
    # 备注
    remark: Optional[str] = Field(default=None, description="备注")
    
    class Settings:
        name = "flight_plans"
