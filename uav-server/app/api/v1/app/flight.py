"""
飞行计划模块 API

提供飞行计划的创建、提交、查询、取消等接口
"""

from datetime import datetime
from typing import Optional, List

from fastapi import APIRouter, Depends, HTTPException, status, Query
from beanie import PydanticObjectId

from app.api.v1.auth import get_current_user
from app.models import User, Device, FlightPlan
from app.schemas.base import ResponseModel, PageResult
from app.core.security import generate_unique_id

router = APIRouter()


@router.post("/plan/create", response_model=ResponseModel)
async def create_flight_plan(
    data: dict,
    current_user: User = Depends(get_current_user)
):
    """
    创建飞行计划

    创建新的飞行计划（草稿状态）

    Args:
        data: 飞行计划数据
        current_user: 当前用户

    Returns:
        创建结果，包含计划ID和冲突检测结果

    认证:
        需要 Bearer Token
    """
    # 验证设备是否存在且属于当前用户
    device_id = data.get("deviceId")
    device = await Device.get(device_id)
    if not device or device.deleted:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="设备不存在"
        )
    if device.user_id != str(current_user.id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="无权使用该设备"
        )

    # 解析时间
    start_time = datetime.fromisoformat(data.get("startTime").replace('Z', '+00:00'))
    end_time = datetime.fromisoformat(data.get("endTime").replace('Z', '+00:00'))

    # 创建飞行计划
    plan = FlightPlan(
        plan_no=generate_unique_id("P"),
        user_id=str(current_user.id),
        device_id=device_id,
        plan_status=0,  # 草稿
        flight_purpose=data.get("flightPurpose"),
        flight_type=data.get("flightType"),
        start_time=start_time,
        end_time=end_time,
        max_height=data.get("maxHeight"),
        flight_speed=data.get("flightSpeed"),
        flight_area=data.get("flightArea"),
        center=data.get("center"),
        address=data.get("address"),
        area_radius=data.get("areaRadius"),
        area_size=data.get("areaSize")
    )
    await plan.insert()

    # TODO: 空域冲突检测
    conflict_check = {
        "hasConflict": False,
        "conflictPlans": []
    }

    print(f"[FLIGHT] 用户 {current_user.phone} 创建飞行计划: {plan.plan_no}")

    return ResponseModel(
        code=200,
        message="飞行计划创建成功",
        data={
            "planId": str(plan.id),
            "planNo": plan.plan_no,
            "planStatus": plan.plan_status,
            "conflictCheck": conflict_check
        }
    )


@router.post("/plan/submit/{plan_id}", response_model=ResponseModel)
async def submit_flight_plan(
    plan_id: str,
    current_user: User = Depends(get_current_user)
):
    """
    提交飞行计划

    将草稿状态的飞行计划提交审核

    Args:
        plan_id: 计划ID
        current_user: 当前用户

    Returns:
        提交结果

    认证:
        需要 Bearer Token
    """
    plan = await FlightPlan.get(plan_id)
    if not plan or plan.deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="飞行计划不存在"
        )

    # 检查权限
    if plan.user_id != str(current_user.id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="无权操作该飞行计划"
        )

    # 检查状态
    if plan.plan_status != 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="只有草稿状态的计划可以提交"
        )

    # 更新状态
    plan.plan_status = 1  # 待审核
    plan.submit_time = datetime.utcnow()
    plan.update_time = datetime.utcnow()

    # 添加审计日志
    plan.audit_logs.append({
        "from_status": 0,
        "to_status": 1,
        "operator_type": 1,
        "operator_name": current_user.phone,
        "remark": "提交审核",
        "create_time": datetime.utcnow()
    })

    await plan.save()

    print(f"[FLIGHT] 用户 {current_user.phone} 提交飞行计划: {plan.plan_no}")

    return ResponseModel(
        code=200,
        message="飞行计划提交成功",
        data={
            "planId": str(plan.id),
            "planStatus": plan.plan_status,
            "submitTime": plan.submit_time.isoformat()
        }
    )


@router.post("/plan/cancel/{plan_id}", response_model=ResponseModel)
async def cancel_flight_plan(
    plan_id: str,
    data: Optional[dict] = None,
    current_user: User = Depends(get_current_user)
):
    """
    取消飞行计划

    取消已提交或审核通过的飞行计划

    Args:
        plan_id: 计划ID
        data: 取消原因（可选）
        current_user: 当前用户

    Returns:
        取消结果

    认证:
        需要 Bearer Token
    """
    plan = await FlightPlan.get(plan_id)
    if not plan or plan.deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="飞行计划不存在"
        )

    # 检查权限
    if plan.user_id != str(current_user.id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="无权操作该飞行计划"
        )

    # 检查状态（只能取消待审核或通过的计划）
    if plan.plan_status not in [1, 2]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="当前状态的计划无法取消"
        )

    cancel_reason = data.get("cancelReason") if data else None

    # 更新状态
    old_status = plan.plan_status
    plan.plan_status = 4  # 已取消
    plan.cancel_time = datetime.utcnow()
    plan.cancel_reason = cancel_reason
    plan.update_time = datetime.utcnow()

    # 添加审计日志
    plan.audit_logs.append({
        "from_status": old_status,
        "to_status": 4,
        "operator_type": 1,
        "operator_name": current_user.phone,
        "remark": f"取消计划: {cancel_reason}" if cancel_reason else "取消计划",
        "create_time": datetime.utcnow()
    })

    await plan.save()

    print(f"[FLIGHT] 用户 {current_user.phone} 取消飞行计划: {plan.plan_no}")

    return ResponseModel(
        code=200,
        message="飞行计划已取消",
        data={
            "planId": str(plan.id),
            "planStatus": plan.plan_status,
            "cancelTime": plan.cancel_time.isoformat()
        }
    )


@router.get("/plan/list", response_model=ResponseModel[PageResult[FlightPlan]])
async def get_flight_plan_list(
    page: int = Query(1, ge=1, description="页码"),
    size: int = Query(10, ge=1, le=100, description="每页数量"),
    status: Optional[int] = Query(None, description="状态筛选"),
    start_date: Optional[str] = Query(None, description="开始日期"),
    end_date: Optional[str] = Query(None, description="结束日期"),
    current_user: User = Depends(get_current_user)
):
    """
    获取飞行计划列表

    返回当前用户的飞行计划列表

    Args:
        page: 页码
        size: 每页数量
        status: 状态筛选
        start_date: 开始日期
        end_date: 结束日期
        current_user: 当前用户

    Returns:
        飞行计划列表

    认证:
        需要 Bearer Token
    """
    # 构建查询条件
    query = {"user_id": str(current_user.id), "deleted": False}
    if status is not None:
        query["plan_status"] = status

    # 日期筛选
    if start_date or end_date:
        time_query = {}
        if start_date:
            time_query["$gte"] = datetime.fromisoformat(start_date.replace('Z', '+00:00'))
        if end_date:
            time_query["$lte"] = datetime.fromisoformat(end_date.replace('Z', '+00:00'))
        if time_query:
            query["start_time"] = time_query

    # 查询总数
    total = await FlightPlan.find(query).count()

    # 查询数据
    skip = (page - 1) * size
    plans = await FlightPlan.find(query).skip(skip).limit(size).sort(-FlightPlan.create_time).to_list()

    return ResponseModel(
        code=200,
        message="success",
        data=PageResult(
            total=total,
            page=page,
            size=size,
            list=plans
        )
    )


@router.get("/plan/{plan_id}", response_model=ResponseModel[FlightPlan])
async def get_flight_plan_detail(
    plan_id: str,
    current_user: User = Depends(get_current_user)
):
    """
    获取飞行计划详情

    获取指定飞行计划的详细信息

    Args:
        plan_id: 计划ID
        current_user: 当前用户

    Returns:
        飞行计划详情

    认证:
        需要 Bearer Token
    """
    plan = await FlightPlan.get(plan_id)
    if not plan or plan.deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="飞行计划不存在"
        )

    # 检查权限
    if plan.user_id != str(current_user.id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="无权访问该飞行计划"
        )

    return ResponseModel(
        code=200,
        message="success",
        data=plan
    )


@router.post("/activation/code/{plan_id}", response_model=ResponseModel)
async def get_activation_code(
    plan_id: str,
    current_user: User = Depends(get_current_user)
):
    """
    获取激活码

    为审核通过的飞行计划生成激活码

    Args:
        plan_id: 计划ID
        current_user: 当前用户

    Returns:
        激活码信息

    认证:
        需要 Bearer Token
    """
    plan = await FlightPlan.get(plan_id)
    if not plan or plan.deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="飞行计划不存在"
        )

    # 检查权限
    if plan.user_id != str(current_user.id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="无权访问该飞行计划"
        )

    # 检查状态
    if plan.plan_status != 2:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="只有审核通过的计划可以获取激活码"
        )

    # TODO: 实现激活码生成逻辑
    import random
    activation_code = ''.join(random.choices('0123456789ABCDEF', k=16))

    return ResponseModel(
        code=200,
        message="success",
        data={
            "planId": str(plan.id),
            "activationCode": activation_code,
            "expireTime": plan.end_time.isoformat() if plan.end_time else None
        }
    )


@router.post("/activation/refresh/{plan_id}", response_model=ResponseModel)
async def refresh_activation_code(
    plan_id: str,
    current_user: User = Depends(get_current_user)
):
    """
    刷新激活码

    重新生成飞行计划的激活码

    Args:
        plan_id: 计划ID
        current_user: 当前用户

    Returns:
        新的激活码信息

    认证:
        需要 Bearer Token
    """
    plan = await FlightPlan.get(plan_id)
    if not plan or plan.deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="飞行计划不存在"
        )

    # 检查权限
    if plan.user_id != str(current_user.id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="无权访问该飞行计划"
        )

    # 检查状态
    if plan.plan_status != 2:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="只有审核通过的计划可以刷新激活码"
        )

    # TODO: 实现激活码刷新逻辑
    import random
    activation_code = ''.join(random.choices('0123456789ABCDEF', k=16))

    print(f"[FLIGHT] 用户 {current_user.phone} 刷新激活码: {plan.plan_no}")

    return ResponseModel(
        code=200,
        message="激活码已刷新",
        data={
            "planId": str(plan.id),
            "activationCode": activation_code,
            "expireTime": plan.end_time.isoformat() if plan.end_time else None
        }
    )
