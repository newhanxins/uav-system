"""
设备模块 API

提供无人机设备的增删改查等管理接口
"""

from datetime import datetime
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status, Query
from beanie import PydanticObjectId

from app.api.v1.auth import get_current_user
from app.models import User, Device
from app.schemas.base import ResponseModel, PageParams, PageResult
from app.core.security import generate_unique_id

router = APIRouter()


@router.get("/list", response_model=ResponseModel[PageResult[Device]])
async def get_device_list(
    page: int = Query(1, ge=1, description="页码"),
    size: int = Query(10, ge=1, le=100, description="每页数量"),
    status: Optional[int] = Query(None, description="状态筛选"),
    current_user: User = Depends(get_current_user)
):
    """
    获取设备列表

    返回当前用户的无人机设备列表，支持分页和状态筛选

    Args:
        page: 页码，从1开始
        size: 每页数量
        status: 状态筛选（可选）
        current_user: 当前用户

    Returns:
        设备列表分页数据

    认证:
        需要 Bearer Token
    """
    # 构建查询条件
    query = {"user_id": str(current_user.id), "deleted": False}
    if status is not None:
        query["status"] = status

    # 查询总数
    total = await Device.find(query).count()

    # 查询数据
    skip = (page - 1) * size
    devices = await Device.find(query).skip(skip).limit(size).sort(-Device.create_time).to_list()

    return ResponseModel(
        code=200,
        message="success",
        data=PageResult(
            total=total,
            page=page,
            size=size,
            list=devices
        )
    )


@router.post("/add", response_model=ResponseModel[Device])
async def add_device(
    data: dict,
    current_user: User = Depends(get_current_user)
):
    """
    添加设备

    为当前用户添加新的无人机设备

    Args:
        data: 设备信息
        current_user: 当前用户

    Returns:
        创建成功的设备信息

    认证:
        需要 Bearer Token
    """
    # 检查SN码是否已存在
    existing = await Device.find_one({"sn_code": data.get("sn_code"), "deleted": False})
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="设备SN码已存在"
        )

    # 创建设备
    device = Device(
        device_no=generate_unique_id("D"),
        user_id=str(current_user.id),
        sn_code=data.get("sn_code"),
        product_model=data.get("product_model"),
        product_name=data.get("product_name"),
        manufacturer=data.get("manufacturer"),
        weight=data.get("weight"),
        uav_type=data.get("uav_type"),
        uav_category=data.get("uav_category"),
        max_flight_height=data.get("max_flight_height", 120),
        max_flight_speed=data.get("max_flight_speed"),
        registration_no=data.get("registration_no"),
        status=1
    )
    await device.insert()

    print(f"[DEVICE] 用户 {current_user.phone} 添加设备: {device.device_no}")

    return ResponseModel(
        code=200,
        message="设备添加成功",
        data=device
    )


@router.get("/{device_id}", response_model=ResponseModel[Device])
async def get_device_detail(
    device_id: str,
    current_user: User = Depends(get_current_user)
):
    """
    获取设备详情

    获取指定设备的详细信息

    Args:
        device_id: 设备ID
        current_user: 当前用户

    Returns:
        设备详细信息

    认证:
        需要 Bearer Token
    """
    device = await Device.get(device_id)
    if not device or device.deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="设备不存在"
        )

    # 检查权限
    if device.user_id != str(current_user.id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="无权访问该设备"
        )

    return ResponseModel(
        code=200,
        message="success",
        data=device
    )


@router.put("/{device_id}", response_model=ResponseModel[Device])
async def update_device(
    device_id: str,
    data: dict,
    current_user: User = Depends(get_current_user)
):
    """
    更新设备

    更新指定设备的信息

    Args:
        device_id: 设备ID
        data: 更新的设备信息
        current_user: 当前用户

    Returns:
        更新后的设备信息

    认证:
        需要 Bearer Token
    """
    device = await Device.get(device_id)
    if not device or device.deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="设备不存在"
        )

    # 检查权限
    if device.user_id != str(current_user.id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="无权修改该设备"
        )

    # 更新字段
    update_fields = [
        "product_model", "product_name", "manufacturer", "weight",
        "uav_type", "uav_category", "max_flight_height", "max_flight_speed",
        "registration_no", "registration_status", "status", "remark"
    ]

    for field in update_fields:
        if field in data:
            setattr(device, field, data[field])

    device.update_time = datetime.utcnow()
    await device.save()

    print(f"[DEVICE] 用户 {current_user.phone} 更新设备: {device.device_no}")

    return ResponseModel(
        code=200,
        message="设备更新成功",
        data=device
    )


@router.delete("/{device_id}", response_model=ResponseModel)
async def delete_device(
    device_id: str,
    current_user: User = Depends(get_current_user)
):
    """
    删除设备

    软删除指定设备

    Args:
        device_id: 设备ID
        current_user: 当前用户

    Returns:
        删除结果

    认证:
        需要 Bearer Token
    """
    device = await Device.get(device_id)
    if not device or device.deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="设备不存在"
        )

    # 检查权限
    if device.user_id != str(current_user.id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="无权删除该设备"
        )

    # 软删除
    device.deleted = True
    device.update_time = datetime.utcnow()
    await device.save()

    print(f"[DEVICE] 用户 {current_user.phone} 删除设备: {device.device_no}")

    return ResponseModel(
        code=200,
        message="设备删除成功",
        data={"device_id": device_id}
    )
