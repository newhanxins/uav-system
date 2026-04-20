@echo off
chcp 65001 >nul
echo ==========================================
echo  无人机飞行申请系统 - 开发环境初始化脚本
echo ==========================================
echo.

REM 检查 Python 版本
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到 Python，请先安装 Python 3.11+
    exit /b 1
)

echo [1/5] 检查 Python 版本...
python --version

echo.
echo [2/5] 创建虚拟环境...
if exist venv (
    echo 虚拟环境已存在，跳过创建
) else (
    python -m venv venv
    echo 虚拟环境创建完成
)

echo.
echo [3/5] 激活虚拟环境并安装依赖...
call venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 (
    echo [错误] 依赖安装失败
    exit /b 1
)
echo 依赖安装完成

echo.
echo [4/5] 检查环境变量配置...
if exist .env (
    echo 环境变量文件已存在
) else (
    if exist .env.example (
        copy .env.example .env
        echo 已创建 .env 文件，请编辑配置您的数据库连接
    ) else (
        echo [警告] 未找到 .env.example 文件
    )
)

echo.
echo [5/5] 检查 MongoDB 连接...
python -c "import sys; sys.path.insert(0, '.'); from app.config import settings; print(f'MongoDB URL: {settings.MONGODB_URL}')"

echo.
echo ==========================================
echo  初始化完成！
echo ==========================================
echo.
echo 启动服务命令:
echo   python run.py
echo.
echo 或手动启动:
echo   venv\Scripts\activate
echo   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
echo.
echo API 文档地址:
echo   http://localhost:8000/docs
echo.
pause
