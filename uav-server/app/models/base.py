"""
基础模型模块

定义所有文档模型的基类，包含通用字段和方法
"""

from datetime import datetime
from typing import Optional

from beanie import Document
from pydantic import Field


class BaseDocument(Document):
    """
    文档模型基类
    
    所有 MongoDB 文档模型都继承此类，包含通用字段：
    - create_time: 创建时间
    - update_time: 更新时间
    - deleted: 软删除标记
    
    Attributes:
        create_time: 文档创建时间，自动设置
        update_time: 文档更新时间，自动更新
        deleted: 软删除标记，True表示已删除
    """
    
    # 创建时间，默认当前时间
    create_time: datetime = Field(
        default_factory=datetime.utcnow,
        description="创建时间"
    )
    
    # 更新时间，默认当前时间
    update_time: datetime = Field(
        default_factory=datetime.utcnow,
        description="更新时间"
    )
    
    # 软删除标记
    deleted: bool = Field(
        default=False,
        description="是否已删除"
    )
    
    class Settings:
        """Beanie 配置"""
        # 是否使用状态管理
        use_state_management = True
        
        # 状态管理替换对象
        state_management_replace_objects = False
    
    async def soft_delete(self) -> None:
        """
        软删除文档
        
        将 deleted 标记设置为 True，而不是真正删除文档
        这样可以保留历史数据，便于审计和恢复
        """
        self.deleted = True
        self.update_time = datetime.utcnow()
        await self.save()
    
    async def restore(self) -> None:
        """
        恢复软删除的文档
        
        将 deleted 标记设置为 False
        """
        self.deleted = False
        self.update_time = datetime.utcnow()
        await self.save()
    
    async def before_update(self) -> None:
        """
        更新前的钩子
        
        自动更新 update_time 字段
        """
        self.update_time = datetime.utcnow()
