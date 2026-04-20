"""
审计日志模型
"""

from datetime import datetime
from typing import Optional

from pydantic import Field

from app.models.base import BaseDocument


class AuditLog(BaseDocument):
    """
    审计日志文档模型
    
    记录重要操作的审计日志
    """
    
    # 业务类型
    biz_type: str = Field(..., description="业务类型")
    
    # 业务ID
    biz_id: str = Field(..., description="业务ID")
    
    # 操作类型
    action: str = Field(..., description="操作类型")
    
    # 操作人ID
    operator_id: str = Field(..., description="操作人ID")
    
    # 操作人名称
    operator_name: str = Field(..., description="操作人名称")
    
    # 操作人类型: 1-用户, 2-系统, 3-管理员
    operator_type: int = Field(..., description="操作人类型")
    
    # 操作内容
    content: Optional[str] = Field(default=None, description="操作内容")
    
    # 操作前数据
    before_data: Optional[dict] = Field(default=None, description="操作前数据")
    
    # 操作后数据
    after_data: Optional[dict] = Field(default=None, description="操作后数据")
    
    # 操作IP
    ip: Optional[str] = Field(default=None, description="操作IP")
    
    # 操作时间
    operate_time: datetime = Field(default_factory=datetime.utcnow, description="操作时间")
    
    class Settings:
        name = "audit_logs"
