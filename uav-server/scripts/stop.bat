@echo off
chcp 65001 >nul
echo ==========================================
echo  无人机飞行申请系统 - 停止服务脚本
echo ==========================================
echo.

REM 查找并停止 Python 进程 (uvicorn)
echo [1/2] 查找服务进程...

for /f "tokens=2 delims=," %%a in ('tasklist /FI "IMAGENAME eq python.exe" /FO CSV /NH ^| findstr "uvicorn"') do (
    set PID=%%a
    set PID=!PID:"=!
    echo 找到进程 PID: !PID!
    
    echo [2/2] 停止服务...
    taskkill /PID !PID! /F >nul 2>&1
    if errorlevel 1 (
        echo [错误] 停止服务失败
        exit /b 1
    ) else (
        echo [成功] 服务已停止
    )
)

if not defined PID (
    echo [警告] 未找到运行中的服务进程
)

echo.
echo ==========================================
echo  操作完成
echo ==========================================
pause
