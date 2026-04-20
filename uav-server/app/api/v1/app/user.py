"""
用户模块 API - 用户端

提供用户信息管理、实名认证等接口
"""

from fastapi import APIRouter, Depends

from app.api.v1.auth import get_current_user
from app.models import User
from app.schemas.base import ResponseModel
from app.schemas.user import UserInfoResponse, RealnameSubmitRequest

router = APIRouter()


@router.get("/info", response_model=ResponseModel[UserInfoResponse])
async def get_user_info(current_user: User = Depends(get_current_user)):
    """
    获取当前用户信息

    返回当前登录用户的详细信息

    Args:
        current_user: 当前用户（通过依赖注入获取）

    Returns:
        用户信息

    认证:
        需要 Bearer Token

    示例响应:
        ```json
        {
            "code": 200,
            "message": "success",
            "data": {
                "user_id": "661f...",
                "user_no": "U202404170001",
                "phone": "138****8000",
                "nickname": "飞手001",
                "avatar": "https://...",
                "user_type": 1,
                "real_name_status": 2
            }
        }
        ```
    """
    return ResponseModel(
        code=200,
        message="success",
        data=UserInfoResponse(
            user_id=str(current_user.id),
            user_no=current_user.user_no,
            phone=mask_phone(current_user.phone),
            nickname=current_user.nickname,
            avatar=current_user.avatar,
            user_type=current_user.user_type,
            real_name_status=current_user.real_name_status
        )
    )


@router.post("/realname/submit", response_model=ResponseModel)
async def submit_realname(
    request: RealnameSubmitRequest,
    current_user: User = Depends(get_current_user)
):
    """
    提交实名认证

    提交用户真实姓名和身份证号进行实名认证

    Args:
        request: 包含真实姓名和身份证号的请求体
        current_user: 当前用户

    Returns:
        提交结果

    认证:
        需要 Bearer Token

    示例:
        ```json
        {
            "realName": "张三",
            "idCard": "110101199001011234"
        }
        ```
    """
    # TODO: 实现实名认证逻辑
    # 1. 验证身份证格式
    # 2. 保存实名信息
    # 3. 调用实名认证服务

    return ResponseModel(
        code=200,
        message="实名认证提交成功",
        data={
            "auth_status": 1,
            "submit_time": "2024-04-17T10:00:00Z"
        }
    )


@router.post("/password/change", response_model=ResponseModel)
async def change_password(
    data: dict,
    current_user: User = Depends(get_current_user)
):
    """
    修改密码

    修改当前用户的登录密码

    Args:
        data: 包含旧密码和新密码
        current_user: 当前用户

    Returns:
        修改结果

    认证:
        需要 Bearer Token

    示例:
        ```json
        {
            "oldPassword": "password123",
            "newPassword": "newpassword456"
        }
        ```
    """
    from app.core.security import verify_password, get_password_hash

    old_password = data.get("oldPassword")
    new_password = data.get("newPassword")

    if not old_password or not new_password:
        return ResponseModel(code=400, message="请提供旧密码和新密码")

    # 验证旧密码
    if not current_user.password or not verify_password(old_password, current_user.password):
        return ResponseModel(code=400, message="旧密码错误")

    # 更新密码
    current_user.password = get_password_hash(new_password)
    await current_user.save()

    print(f"[USER] 用户 {current_user.phone} 修改密码")

    return ResponseModel(code=200, message="密码修改成功")


def mask_phone(phone: str) -> str:
    """
    手机号脱敏

    将手机号中间4位替换为星号

    Args:
        phone: 原始手机号

    Returns:
        脱敏后的手机号，如 "138****8000"
    """
    if not phone or len(phone) != 11:
        return phone
    return phone[:3] + "****" + phone[7:]
