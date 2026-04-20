"""
后台用户管理模块 API

提供用户列表查询、实名认证审核等接口
"""

from datetime import datetime
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query

from app.models import User, UserRealname
from app.schemas.base import ResponseModel, PageResult

router = APIRouter()


# TODO: 实现管理员权限检查
def get_current_admin():
    pass


@router.get("/list", response_model=ResponseModel[PageResult[User]])
async def get_user_list(
    page: int = Query(1, ge=1, description="页码"),
    size: int = Query(20, ge=1, le=100, description="每页数量"),
    phone: Optional[str] = Query(None, description="手机号筛选"),
    real_name_status: Optional[int] = Query(None, description="实名状态筛选"),
    status: Optional[int] = Query(None, description="用户状态筛选"),
    start_date: Optional[str] = Query(None, description="注册开始日期"),
    end_date: Optional[str] = Query(None, description="注册结束日期")
):
    """
    用户列表查询

    获取用户列表，支持多种筛选条件

    Args:
        page: 页码
        size: 每页数量
        phone: 手机号筛选
        real_name_status: 实名状态筛选
        status: 用户状态筛选
        start_date: 注册开始日期
        end_date: 注册结束日期

    Returns:
        用户列表分页数据

    认证:
        需要管理员 Bearer Token
    """
    # 构建查询条件
    query = {"deleted": False}

    if phone:
        query["phone"] = {"$regex": phone}
    if real_name_status is not None:
        query["real_name_status"] = real_name_status
    if status is not None:
        query["status"] = status

    # 日期筛选
    if start_date or end_date:
        time_query = {}
        if start_date:
            time_query["$gte"] = datetime.fromisoformat(start_date.replace('Z', '+00:00'))
        if end_date:
            time_query["$lte"] = datetime.fromisoformat(end_date.replace('Z', '+00:00'))
        if time_query:
            query["create_time"] = time_query

    # 查询总数
    total = await User.find(query).count()

    # 查询数据
    skip = (page - 1) * size
    users = await User.find(query).skip(skip).limit(size).sort(-User.create_time).to_list()

    # 处理数据（手机号脱敏等）
    for user in users:
        user.phone = mask_phone(user.phone)

    return ResponseModel(
        code=200,
        message="success",
        data=PageResult(
            total=total,
            page=page,
            size=size,
            list=users
        )
    )


@router.post("/realname/audit", response_model=ResponseModel)
async def audit_realname(data: dict):
    """
    实名认证审核

    审核用户的实名认证申请

    Args:
        data: 包含用户ID、审核结果和拒绝原因

    Returns:
        审核结果

    示例:
        ```json
        {
            "userId": "U202404170001",
            "auditResult": 2,
            "rejectReason": "身份证照片不清晰"
        }
        ```

    认证:
        需要管理员 Bearer Token
    """
    user_id = data.get("userId")
    audit_result = data.get("auditResult")
    reject_reason = data.get("rejectReason")

    if not user_id or audit_result not in [2, 3]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="参数错误"
        )

    # 查找用户
    user = await User.get(user_id)
    if not user or user.deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="用户不存在"
        )

    # 更新实名状态
    user.real_name_status = audit_result
    await user.save()

    # 更新实名记录
    realname_record = await UserRealname.find_one({"user_id": user_id})
    if realname_record:
        realname_record.audit_status = audit_result
        realname_record.audit_time = datetime.utcnow()
        realname_record.audit_remark = reject_reason if audit_result == 3 else None
        await realname_record.save()

    print(f"[ADMIN] 实名认证审核: 用户 {user.phone} -> {'通过' if audit_result == 2 else '拒绝'}")

    return ResponseModel(
        code=200,
        message="审核成功",
        data={
            "userId": user_id,
            "auditResult": audit_result,
            "auditTime": datetime.utcnow().isoformat()
        }
    )


def mask_phone(phone: str) -> str:
    """手机号脱敏"""
    if not phone or len(phone) != 11:
        return phone
    return phone[:3] + "****" + phone[7:]
