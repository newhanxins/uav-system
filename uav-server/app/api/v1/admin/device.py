"""
后台设备管理模块 API

提供设备列表查询等接口
"""

from typing import Optional
from fastapi import APIRouter, Query

from app.models import Device
from app.schemas.base import ResponseModel, PageResult

router = APIRouter()


@router.get("/list", response_model=ResponseModel[PageResult[Device]])
async def get_device_list(
    page: int = Query(1, ge=1, description="页码"),
    size: int = Query(20, ge=1, le=100, description="每页数量"),
    sn_code: Optional[str] = Query(None, description="SN码筛选"),
    product_model: Optional[str] = Query(None, description="产品型号筛选"),
    status: Optional[int] = Query(None, description="状态筛选")
):
    """
    设备列表查询

    获取所有设备列表，支持多种筛选条件

    Args:
        page: 页码
        size: 每页数量
        sn_code: SN码筛选
        product_model: 产品型号筛选
        status: 状态筛选

    Returns:
        设备列表分页数据

    认证:
        需要管理员 Bearer Token
    """
    # 构建查询条件
    query = {"deleted": False}

    if sn_code:
        query["sn_code"] = {"$regex": sn_code}
    if product_model:
        query["product_model"] = {"$regex": product_model}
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
