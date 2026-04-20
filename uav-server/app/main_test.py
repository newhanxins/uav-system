"""
FastAPI 测试版本 - 不依赖MongoDB

用于测试接口功能，数据存储在内存中
"""

from contextlib import asynccontextmanager
from datetime import datetime
from typing import Dict, List, Optional

from fastapi import FastAPI, Request, HTTPException, status, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, Field

from app.config import settings
from app.core.security import (
    get_password_hash,
    verify_password,
    create_access_token,
    create_refresh_token,
    decode_token,
    generate_unique_id,
)

# 内存数据存储
users_db: Dict[str, dict] = {}
phones_db: Dict[str, str] = {}  # phone -> user_id


# 请求/响应模型
class ResponseModel(BaseModel):
    code: int = 200
    message: str = "success"
    data: Optional[dict] = None
    timestamp: int = Field(default_factory=lambda: int(datetime.utcnow().timestamp() * 1000))


class RegisterRequest(BaseModel):
    phone: str
    verifyCode: str
    password: Optional[str] = None


class LoginRequest(BaseModel):
    phone: str
    verifyCode: Optional[str] = None
    password: Optional[str] = None


class TokenResponse(BaseModel):
    user_id: str
    user_no: str
    access_token: str
    refresh_token: str
    expires_in: int


class RefreshTokenRequest(BaseModel):
    refreshToken: str


# 安全方案
security = HTTPBearer(auto_error=False)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期"""
    print("[START] Test server starting...")
    yield
    print("[STOP] Test server stopped")


# 创建 FastAPI 应用
app = FastAPI(
    title=f"{settings.APP_NAME} (Test Mode)",
    description="测试模式 - 数据存储在内存中",
    version=settings.APP_VERSION,
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# 认证依赖
async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    if not credentials:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    payload = decode_token(credentials.credentials)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid token")
    
    user_id = payload.get("sub")
    if not user_id or user_id not in users_db:
        raise HTTPException(status_code=401, detail="User not found")
    
    return users_db[user_id]


# ========== 认证接口 ==========

@app.post("/api/v1/auth/register", response_model=ResponseModel)
async def register(request: RegisterRequest):
    """用户注册"""
    # 检查手机号
    if request.phone in phones_db:
        raise HTTPException(status_code=400, detail="Phone already registered")
    
    # 创建用户
    user_id = generate_unique_id("U")
    user_no = generate_unique_id("U")
    
    user = {
        "id": user_id,
        "user_no": user_no,
        "phone": request.phone,
        "password": get_password_hash(request.password) if request.password else None,
        "nickname": None,
        "avatar": None,
        "user_type": 1,
        "status": 1,
        "real_name_status": 0,
        "create_time": datetime.utcnow().isoformat(),
    }
    
    users_db[user_id] = user
    phones_db[request.phone] = user_id
    
    # 生成Token
    access_token = create_access_token(subject=user_id)
    refresh_token = create_refresh_token(subject=user_id)
    
    return ResponseModel(
        data={
            "user_id": user_id,
            "user_no": user_no,
            "access_token": access_token,
            "refresh_token": refresh_token,
            "expires_in": settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60
        }
    )


@app.post("/api/v1/auth/login", response_model=ResponseModel)
async def login(request: LoginRequest):
    """用户登录"""
    # 查找用户
    if request.phone not in phones_db:
        raise HTTPException(status_code=400, detail="Phone not registered")
    
    user_id = phones_db[request.phone]
    user = users_db[user_id]
    
    # 验证密码
    if request.password:
        if not user.get("password"):
            raise HTTPException(status_code=400, detail="Password not set")
        if not verify_password(request.password, user["password"]):
            raise HTTPException(status_code=400, detail="Invalid password")
    
    # 生成Token
    access_token = create_access_token(subject=user_id)
    refresh_token = create_refresh_token(subject=user_id)
    
    return ResponseModel(
        data={
            "user_id": user_id,
            "user_no": user["user_no"],
            "access_token": access_token,
            "refresh_token": refresh_token,
            "expires_in": settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60
        }
    )


@app.post("/api/v1/auth/refresh", response_model=ResponseModel)
async def refresh_token(request: RefreshTokenRequest):
    """刷新Token"""
    payload = decode_token(request.refreshToken)
    if not payload or payload.get("type") != "refresh":
        raise HTTPException(status_code=401, detail="Invalid refresh token")
    
    user_id = payload.get("sub")
    if not user_id or user_id not in users_db:
        raise HTTPException(status_code=401, detail="User not found")
    
    access_token = create_access_token(subject=user_id)
    
    return ResponseModel(
        data={
            "access_token": access_token,
            "expires_in": settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60
        }
    )


@app.post("/api/v1/auth/sms/send", response_model=ResponseModel)
async def send_sms(phone: str, biz_type: str):
    """发送短信验证码"""
    return ResponseModel(
        data={"expire_seconds": 300}
    )


# ========== 用户接口 ==========

@app.get("/api/v1/user/info", response_model=ResponseModel)
async def get_user_info(current_user: dict = Depends(get_current_user)):
    """获取用户信息"""
    return ResponseModel(
        data={
            "user_id": current_user["id"],
            "user_no": current_user["user_no"],
            "phone": current_user["phone"][:3] + "****" + current_user["phone"][7:],
            "nickname": current_user.get("nickname"),
            "avatar": current_user.get("avatar"),
            "user_type": current_user["user_type"],
            "real_name_status": current_user["real_name_status"],
        }
    )


# ========== 健康检查 ==========

@app.get("/")
async def root():
    """根路径"""
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "mode": "test",
        "docs_url": "/docs"
    }


@app.get("/health")
async def health_check():
    """健康检查"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "users_count": len(users_db)
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main_test:app", host="0.0.0.0", port=8000, reload=True)
