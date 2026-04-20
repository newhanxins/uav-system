#!/bin/bash

# 无人机飞行申请系统 - 服务状态检查脚本

echo "=========================================="
echo "  无人机飞行申请系统 - 服务状态检查"
echo "=========================================="
echo

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

SERVICE_NAME="uav-server"

echo -e "${BLUE}[1/4] 检查服务进程...${NC}"

# 检查 systemd 服务
if systemctl list-units --full -all 2>/dev/null | grep -q "${SERVICE_NAME}.service"; then
    if systemctl is-active --quiet $SERVICE_NAME; then
        echo -e "${GREEN}systemd 服务运行正常${NC}"
        systemctl status $SERVICE_NAME --no-pager 2>/dev/null || true
    else
        echo -e "${YELLOW}systemd 服务未运行${NC}"
    fi
else
    # 检查手动启动的进程
    PID=$(pgrep -f "uvicorn app.main:app" || true)
    if [ -n "$PID" ]; then
        echo -e "${GREEN}手动进程运行中 - PID: $PID${NC}"
        ps -f -p $PID 2>/dev/null || true
    else
        echo -e "${YELLOW}未找到运行中的服务进程${NC}"
    fi
fi

echo
echo -e "${BLUE}[2/4] 检查端口 8000...${NC}"
if command -v ss &> /dev/null; then
    if ss -tulpn 2>/dev/null | grep -q ":8000"; then
        echo -e "${GREEN}端口 8000 正在监听${NC}"
        ss -tulpn | grep ":8000" || true
    else
        echo -e "${YELLOW}端口 8000 未监听${NC}"
    fi
elif command -v netstat &> /dev/null; then
    if netstat -tulpn 2>/dev/null | grep -q ":8000"; then
        echo -e "${GREEN}端口 8000 正在监听${NC}"
        netstat -tulpn | grep ":8000" || true
    else
        echo -e "${YELLOW}端口 8000 未监听${NC}"
    fi
else
    echo -e "${YELLOW}无法检查端口状态（缺少 ss/netstat）${NC}"
fi

echo
echo -e "${BLUE}[3/4] 检查 MongoDB...${NC}"
if command -v mongo &> /dev/null; then
    if mongo --eval "db.version()" > /dev/null 2>&1; then
        echo -e "${GREEN}MongoDB 运行正常${NC}"
        echo "MongoDB 版本: $(mongo --eval "db.version()" --quiet 2>/dev/null)"
        echo
        echo "数据库列表:"
        mongo --eval "db.getMongo().getDBNames().forEach(function(db) { print('  - ' + db); })" --quiet 2>/dev/null || true
        
        # 检查 uav_db 是否存在
        if mongo --eval "db.getMongo().getDBNames()" --quiet 2>/dev/null | grep -q "uav_db"; then
            echo
            echo -e "${GREEN}uav_db 数据库已存在${NC}"
            echo "集合列表:"
            mongo uav_db --eval "db.getCollectionNames().forEach(function(c) { print('  - ' + c); })" --quiet 2>/dev/null || true
        else
            echo
            echo -e "${YELLOW}uav_db 数据库不存在（将在首次连接时自动创建）${NC}"
        fi
    else
        echo -e "${RED}MongoDB 未运行${NC}"
    fi
elif command -v mongosh &> /dev/null; then
    if mongosh --eval "db.version()" > /dev/null 2>&1; then
        echo -e "${GREEN}MongoDB 运行正常 (mongosh)${NC}"
    else
        echo -e "${RED}MongoDB 未运行${NC}"
    fi
else
    echo -e "${YELLOW}未找到 MongoDB 客户端${NC}"
fi

echo
echo -e "${BLUE}[4/4] 检查 Redis (可选)...${NC}"
if command -v redis-cli &> /dev/null; then
    if redis-cli ping > /dev/null 2>&1; then
        echo -e "${GREEN}Redis 运行正常${NC}"
    else
        echo -e "${YELLOW}Redis 未运行（可选组件）${NC}"
    fi
else
    echo -e "${YELLOW}未安装 Redis${NC}"
fi

echo
echo "=========================================="
echo -e "${GREEN}  检查完成${NC}"
echo "=========================================="
