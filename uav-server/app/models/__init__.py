"""
数据模型模块

包含所有 MongoDB 文档模型，使用 Beanie ODM 定义

模型列表:
    - User: 用户模型
    - UserRealname: 实名认证模型
    - Device: 无人机设备模型
    - FlightPlan: 飞行计划模型
    - Activation: 激活码模型
    - FlyZone: 禁飞区/限飞区模型
    - AuditLog: 审计日志模型
    - AdminUser: 管理员模型
"""

from app.models.user import User
from app.models.user_realname import UserRealname
from app.models.device import Device
from app.models.flight_plan import FlightPlan
from app.models.activation import Activation
from app.models.fly_zone import FlyZone
from app.models.audit_log import AuditLog
from app.models.admin import AdminUser

__all__ = [
    "User",
    "UserRealname",
    "Device",
    "FlightPlan",
    "Activation",
    "FlyZone",
    "AuditLog",
    "AdminUser",
]
