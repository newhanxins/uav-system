"""
后台统计模块 API

提供数据统计概览接口
"""

from datetime import datetime, timedelta
from fastapi import APIRouter

from app.models import User, Device, FlightPlan
from app.schemas.base import ResponseModel

router = APIRouter()


@router.get("/overview", response_model=ResponseModel)
async def get_statistics_overview():
    """
    数据统计概览

    获取系统整体统计数据，包括用户、设备、飞行计划等

    Returns:
        统计数据

    认证:
        需要管理员 Bearer Token
    """
    # 获取今日日期范围
    today_start = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
    today_end = today_start + timedelta(days=1)

    # 用户统计
    total_users = await User.find({"deleted": False}).count()
    today_new_users = await User.find({
        "deleted": False,
        "create_time": {"$gte": today_start, "$lt": today_end}
    }).count()
    real_name_verified = await User.find({
        "deleted": False,
        "real_name_status": 2
    }).count()

    # 设备统计
    total_devices = await Device.find({"deleted": False}).count()
    today_new_devices = await Device.find({
        "deleted": False,
        "create_time": {"$gte": today_start, "$lt": today_end}
    }).count()

    # 飞行计划统计
    total_plans = await FlightPlan.find({"deleted": False}).count()
    today_new_plans = await FlightPlan.find({
        "deleted": False,
        "create_time": {"$gte": today_start, "$lt": today_end}
    }).count()
    pending_plans = await FlightPlan.find({
        "deleted": False,
        "plan_status": 1
    }).count()
    approved_plans = await FlightPlan.find({
        "deleted": False,
        "plan_status": 2
    }).count()
    rejected_plans = await FlightPlan.find({
        "deleted": False,
        "plan_status": 3
    }).count()
    cancelled_plans = await FlightPlan.find({
        "deleted": False,
        "plan_status": 4
    }).count()

    return ResponseModel(
        code=200,
        message="success",
        data={
            "userStats": {
                "total": total_users,
                "todayNew": today_new_users,
                "realNameVerified": real_name_verified
            },
            "deviceStats": {
                "total": total_devices,
                "todayNew": today_new_devices
            },
            "planStats": {
                "total": total_plans,
                "todayNew": today_new_plans,
                "pending": pending_plans,
                "approved": approved_plans,
                "rejected": rejected_plans,
                "cancelled": cancelled_plans
            }
        }
    )
