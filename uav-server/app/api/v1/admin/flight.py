"""
后台飞行计划管理模块 API

提供飞行计划列表查询、审核等接口
"""

from datetime import datetime
from typing import Optional
from fastapi import APIRouter, HTTPException, status, Query

from app.models import FlightPlan
from app.schemas.base import ResponseModel, PageResult

router = APIRouter()


@router.get("/plan/list", response_model=ResponseModel[PageResult[FlightPlan]])
async def get_flight_plan_list(
    page: int = Query(1, ge=1, description="页码"),
    size: int = Query(20, ge=1, le=100, description="每页数量"),
    plan_status: Optional[int] = Query(None, description="计划状态筛选"),
    user_id: Optional[str] = Query(None, description="用户ID筛选"),
    device_id: Optional[str] = Query(None, description="设备ID筛选")
):
    """
    飞行计划列表查询

    获取所有飞行计划列表，支持多种筛选条件

    Args:
        page: 页码
        size: 每页数量
        plan_status: 计划状态筛选
        user_id: 用户ID筛选
        device_id: 设备ID筛选

    Returns:
        飞行计划列表分页数据

    认证:
        需要管理员 Bearer Token
    """
    # 构建查询条件
    query = {"deleted": False}

    if plan_status is not None:
        query["plan_status"] = plan_status
    if user_id:
        query["user_id"] = user_id
    if device_id:
        query["device_id"] = device_id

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


@router.post("/plan/audit", response_model=ResponseModel)
async def audit_flight_plan(data: dict):
    """
    飞行计划审核

    审核用户提交的飞行计划

    Args:
        data: 包含计划ID、审核结果和审核备注

    Returns:
        审核结果

    示例:
        ```json
        {
            "planId": "FP202404170001",
            "auditResult": 2,
            "auditRemark": "符合飞行条件，同意申请"
        }
        ```

    认证:
        需要管理员 Bearer Token
    """
    plan_id = data.get("planId")
    audit_result = data.get("auditResult")
    audit_remark = data.get("auditRemark")

    if not plan_id or audit_result not in [2, 3]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="参数错误"
        )

    # 查找计划
    plan = await FlightPlan.get(plan_id)
    if not plan or plan.deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="飞行计划不存在"
        )

    # 检查状态
    if plan.plan_status != 1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="只能审核待审核状态的飞行计划"
        )

    # 更新状态
    old_status = plan.plan_status
    plan.plan_status = audit_result
    plan.audit_time = datetime.utcnow()
    plan.audit_remark = audit_remark
    plan.update_time = datetime.utcnow()

    # 添加审计日志
    plan.audit_logs.append({
        "from_status": old_status,
        "to_status": audit_result,
        "operator_type": 3,
        "operator_name": "admin",
        "remark": audit_remark if audit_result == 2 else f"审核拒绝: {audit_remark}",
        "create_time": datetime.utcnow()
    })

    await plan.save()

    print(f"[ADMIN] 飞行计划审核: {plan.plan_no} -> {'通过' if audit_result == 2 else '拒绝'}")

    return ResponseModel(
        code=200,
        message="审核成功",
        data={
            "planId": plan_id,
            "planStatus": audit_result,
            "auditTime": plan.audit_time.isoformat()
        }
    )
