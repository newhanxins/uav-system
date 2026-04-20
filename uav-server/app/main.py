"""
FastAPI 应用入口模块

本模块是应用的入口点，负责：
1. 创建 FastAPI 应用实例
2. 配置中间件（CORS、日志、异常处理）
3. 注册 API 路由
4. 配置 Swagger 文档
5. 处理应用生命周期事件

启动命令:
    uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

API 文档地址:
    - Swagger UI: http://localhost:8000/docs
    - ReDoc: http://localhost:8000/redoc
    - OpenAPI JSON: http://localhost:8000/openapi.json
"""

from contextlib import asynccontextmanager
from datetime import datetime

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.config import settings
from app.db import connect_to_mongo, close_mongo_connection
from app.api.v1 import api_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    应用生命周期管理
    
    在应用启动时执行初始化，在关闭时执行清理
    
    Yields:
        None
    """
    # 启动事件
    print("[START] Application starting...")
    await connect_to_mongo()
    print(f"[START] {settings.APP_NAME} started successfully")
    
    yield
    
    # 关闭事件
    print("[STOP] Application stopping...")
    await close_mongo_connection()
    print("[STOP] Resources cleaned up")


# 创建 FastAPI 应用实例
app = FastAPI(
    title=settings.APP_NAME,
    description="""
    无人机飞行申请系统 API 文档
    
    ## 功能模块
    
    ### 1. 认证模块
    - 手机号注册/登录
    - JWT Token 认证
    - 密码管理
    
    ### 2. 用户模块
    - 用户信息管理
    - 实名认证
    
    ### 3. 设备模块
    - 无人机管理
    - 实名登记
    
    ### 4. 飞行计划模块
    - 计划创建/提交
    - 空域冲突检测
    - 审批管理
    
    ### 5. 激活模块
    - 激活码生成
    - 设备激活验证
    
    ### 6. 后台管理模块
    - 用户管理
    - 设备管理
    - 数据统计
    
    ## 认证方式
    
    大部分接口需要在请求头中携带 JWT Token：
    ```
    Authorization: Bearer <token>
    ```
    """,
    version=settings.APP_VERSION,
    docs_url="/docs",  # Swagger UI 路径
    redoc_url="/redoc",  # ReDoc 路径
    openapi_url="/openapi.json",  # OpenAPI JSON 路径
    lifespan=lifespan,
)

# 配置 CORS 中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,  # 允许的源
    allow_credentials=settings.CORS_ALLOW_CREDENTIALS,  # 允许携带凭证
    allow_methods=settings.cors_methods_list,  # 允许的方法
    allow_headers=settings.cors_headers_list,  # 允许的头
)


# 全局异常处理
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """
    全局异常处理器

    捕获所有未处理的异常，返回统一的错误响应，并在控制台打印详细错误信息

    Args:
        request: 请求对象
        exc: 异常对象

    Returns:
        JSONResponse: 错误响应
    """
    import traceback

    # 打印详细错误信息到控制台
    print("\n" + "="*80)
    print(f"[ERROR] 请求异常: {request.method} {request.url}")
    print(f"[ERROR] 异常类型: {type(exc).__name__}")
    print(f"[ERROR] 异常信息: {str(exc)}")
    print("[ERROR] 堆栈跟踪:")
    traceback.print_exc()
    print("="*80 + "\n")

    return JSONResponse(
        status_code=500,
        content={
            "code": 500,
            "message": "服务器内部错误",
            "data": None,
            "timestamp": int(datetime.utcnow().timestamp() * 1000),
            "request_id": getattr(request.state, "request_id", None)
        }
    )


# 注册 API 路由
# 所有 v1 版本的 API 都挂载在 /api/v1 路径下
app.include_router(api_router, prefix="/api/v1")


@app.get("/", tags=["健康检查"])
async def root():
    """
    根路径 - 服务状态检查
    
    Returns:
        应用基本信息
    """
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "env": settings.APP_ENV,
        "status": "running",
        "docs_url": "/docs"
    }


@app.get("/health", tags=["健康检查"])
async def health_check():
    """
    健康检查接口
    
    用于负载均衡和监控检查服务状态
    
    Returns:
        健康状态信息
    """
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "version": settings.APP_VERSION
    }


if __name__ == "__main__":
    import uvicorn
    
    # 直接运行此文件时启动服务
    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.APP_DEBUG,
        log_level="info"
    )
