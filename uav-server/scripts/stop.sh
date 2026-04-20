#!/bin/bash

# 无人机飞行申请系统 - 停止服务脚本

set -e

echo "=========================================="
echo "  无人机飞行申请系统 - 停止服务脚本"
echo "=========================================="
echo

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

SERVICE_NAME="uav-server"

# 检查是否为 systemd 管理的服务
if systemctl list-units --full -all | grep -q "${SERVICE_NAME}.service"; then
    echo "[1/2] 检测到 systemd 服务..."
    
    if systemctl is-active --quiet $SERVICE_NAME; then
        echo "[2/2] 停止 systemd 服务..."
        sudo systemctl stop $SERVICE_NAME
        echo -e "${GREEN}[成功] 服务已停止${NC}"
    else
        echo -e "${YELLOW}[提示] 服务当前未运行${NC}"
    fi
    
    echo
    echo "服务状态:"
    sudo systemctl status $SERVICE_NAME --no-pager || true
else
    echo "[1/2] 查找手动启动的进程..."
    
    # 查找 uvicorn 进程
    PID=$(pgrep -f "uvicorn app.main:app" || true)
    
    if [ -n "$PID" ]; then
        echo "找到进程 PID: $PID"
        echo "[2/2] 停止进程..."
        kill -TERM $PID 2>/dev/null || kill -9 $PID 2>/dev/null || true
        sleep 2
        
        # 检查是否还在运行
        if pgrep -f "uvicorn app.main:app" > /dev/null; then
            echo -e "${RED}[错误] 进程未能正常停止${NC}"
            exit 1
        else
            echo -e "${GREEN}[成功] 服务已停止${NC}"
        fi
    else
        echo -e "${YELLOW}[提示] 未找到运行中的服务进程${NC}"
    fi
fi

echo
echo "=========================================="
echo -e "${GREEN}  操作完成${NC}"
echo "=========================================="
