@echo off
chcp 65001 >nul
echo ==========================================
echo  无人机飞行申请系统 - 服务状态检查
echo ==========================================
echo.

echo [1/3] 检查服务进程...
for /f "tokens=2 delims=," %%a in ('tasklist /FI "IMAGENAME eq python.exe" /FO CSV /NH ^| findstr "uvicorn"') do (
    set PID=%%a
    set PID=!PID:"=!
    echo 服务运行中 - PID: !PID!
)
if not defined PID (
    echo [警告] 服务未运行
)

echo.
echo [2/3] 检查端口 8000...
netstat -ano | findstr :8000 | findstr LISTENING >nul
if errorlevel 1 (
    echo 端口 8000 未监听
) else (
    echo 端口 8000 正在监听
    netstat -ano | findstr :8000 | findstr LISTENING
)

echo.
echo [3/3] 检查 MongoDB...
mongo --eval "db.version()" >nul 2>&1
if errorlevel 1 (
    echo [警告] MongoDB 未运行
) else (
    echo MongoDB 运行正常
    mongo --eval "print('数据库列表:'); db.getMongo().getDBNames().forEach(function(db) { print('  - ' + db); })" 2>nul
)

echo.
echo ==========================================
echo  检查完成
echo ==========================================
pause
