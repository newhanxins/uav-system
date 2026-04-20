"""
基础 Schema 模块

定义通用的 Pydantic 模型，包括响应包装器和分页模型
"""

from datetime import datetime
from typing import Generic, Optional, TypeVar, List

from pydantic import BaseModel, Field

# 定义泛型类型变量
T = TypeVar("T")


class ResponseModel(BaseModel, Generic[T]):
    """
    通用响应模型
    
    所有 API 响应都使用此模型包装，统一响应格式
    
    Attributes:
        code: 状态码，200表示成功
        message: 响应消息
        data: 响应数据，类型可变
        timestamp: 响应时间戳
        request_id: 请求ID，用于追踪
    
    示例:
        ```python
        # 成功响应
        ResponseModel(code=200, message="success", data={"id": 1})
        
        # 错误响应
        ResponseModel(code=400, message="参数错误", data=None)
        ```
    """
    
    code: int = Field(
        default=200,
        description="状态码，200表示成功"
    )
    message: str = Field(
        default="success",
        description="响应消息"
    )
    data: Optional[T] = Field(
        default=None,
        description="响应数据"
    )
    timestamp: int = Field(
        default_factory=lambda: int(datetime.utcnow().timestamp() * 1000),
        description="响应时间戳(毫秒)"
    )
    request_id: Optional[str] = Field(
        default=None,
        description="请求ID，用于追踪"
    )
    
    class Config:
        """Pydantic 配置"""
        json_schema_extra = {
            "example": {
                "code": 200,
                "message": "success",
                "data": {},
                "timestamp": 1713240000000,
                "request_id": "uuid"
            }
        }


class PaginationParams(BaseModel):
    """
    分页参数模型
    
    用于分页查询接口的请求参数
    
    Attributes:
        page: 页码，从1开始
        size: 每页数量
    """
    
    page: int = Field(
        default=1,
        ge=1,
        description="页码，从1开始"
    )
    size: int = Field(
        default=20,
        ge=1,
        le=100,
        description="每页数量，最大100"
    )
    
    @property
    def skip(self) -> int:
        """计算跳过的文档数"""
        return (self.page - 1) * self.size


class PaginationResponse(BaseModel, Generic[T]):
    """
    分页响应模型

    分页查询接口的响应数据格式

    Attributes:
        total: 总记录数
        page: 当前页码
        size: 每页数量
        pages: 总页数
        list: 数据列表
    """

    total: int = Field(
        ...,
        description="总记录数"
    )
    page: int = Field(
        ...,
        description="当前页码"
    )
    size: int = Field(
        ...,
        description="每页数量"
    )
    pages: int = Field(
        ...,
        description="总页数"
    )
    list: List[T] = Field(
        ...,
        description="数据列表"
    )

    @classmethod
    def create(
        cls,
        total: int,
        page: int,
        size: int,
        data: List[T]
    ) -> "PaginationResponse[T]":
        """
        创建分页响应

        Args:
            total: 总记录数
            page: 当前页码
            size: 每页数量
            data: 数据列表

        Returns:
            PaginationResponse: 分页响应对象
        """
        pages = (total + size - 1) // size  # 向上取整
        return cls(
            total=total,
            page=page,
            size=size,
            pages=pages,
            list=data
        )


# 简化的分页结果模型（兼容前端）
PageParams = PaginationParams
PageResult = PaginationResponse


class GeoJSONPoint(BaseModel):
    """
    GeoJSON Point 坐标模型
    
    用于表示地理坐标点 [经度, 纬度]
    
    Attributes:
        type: 类型，固定为 "Point"
        coordinates: 坐标数组 [longitude, latitude]
    """
    
    type: str = Field(
        default="Point",
        description="GeoJSON类型"
    )
    coordinates: List[float] = Field(
        ...,
        min_length=2,
        max_length=2,
        description="坐标 [经度, 纬度]"
    )
    
    class Config:
        json_schema_extra = {
            "example": {
                "type": "Point",
                "coordinates": [116.397428, 39.90923]
            }
        }


class GeoJSONPolygon(BaseModel):
    """
    GeoJSON Polygon 多边形模型
    
    用于表示地理多边形区域
    
    Attributes:
        type: 类型，固定为 "Polygon"
        coordinates: 坐标数组，每个元素是一个坐标环
    """
    
    type: str = Field(
        default="Polygon",
        description="GeoJSON类型"
    )
    coordinates: List[List[List[float]]] = Field(
        ...,
        description="多边形坐标环数组"
    )
    
    class Config:
        json_schema_extra = {
            "example": {
                "type": "Polygon",
                "coordinates": [
                    [
                        [116.397428, 39.90923],
                        [116.397428, 39.91923],
                        [116.407428, 39.91923],
                        [116.407428, 39.90923],
                        [116.397428, 39.90923]
                    ]
                ]
            }
        }
