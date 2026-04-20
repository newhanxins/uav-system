#!/bin/bash

# 无人机飞行申请系统 - Linux/Mac 环境初始化脚本

set -e

echo "=========================================="
echo "  无人机飞行申请系统 - 环境初始化脚本"
echo "=========================================="
echo

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# 检查 Python 版本
echo "[1/5] 检查 Python 版本..."
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}[错误] 未检测到 Python3，请先安装 Python 3.11+${NC}"
    exit 1
fi

PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "检测到 Python 版本: $PYTHON_VERSION"

# 检查是否为 Python 3.11+
REQUIRED_VERSION="3.11"
if [ "$(printf '%s\n' "$REQUIRED_VERSION" "$PYTHON_VERSION" | sort -V | head -n1)" != "$REQUIRED_VERSION" ]; then
    echo -e "${YELLOW}[警告] Python 版本低于 3.11，建议升级${NC}"
fi

# 创建虚拟环境
echo
echo "[2/5] 创建虚拟环境..."
if [ -d "venv" ]; then
    echo "虚拟环境已存在，跳过创建"
else
    python3 -m venv venv
    echo -e "${GREEN}虚拟环境创建完成${NC}"
fi

# 激活虚拟环境并安装依赖
echo
echo "[3/5] 激活虚拟环境并安装依赖..."
source venv/bin/activate
pip install --upgrade pip

if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt
    echo -e "${GREEN}依赖安装完成${NC}"
else
    echo -e "${RED}[错误] 未找到 requirements.txt${NC}"
    exit 1
fi

# 检查环境变量配置
echo
echo "[4/5] 检查环境变量配置..."
if [ -f ".env" ]; then
    echo "环境变量文件已存在"
else
    if [ -f ".env.example" ]; then
        cp .env.example .env
        echo -e "${YELLOW}已创建 .env 文件，请编辑配置您的数据库连接${NC}"
    else
        echo -e "${YELLOW}[警告] 未找到 .env.example 文件${NC}"
    fi
fi

# 检查 MongoDB 连接
echo
echo "[5/5] 检查 MongoDB 连接..."
python3 -c "
import sys
sys.path.insert(0, '.')
from app.config import settings
print(f'MongoDB URL: {settings.MONGODB_URL}')
print(f'Database: {settings.MONGODB_DB_NAME}')
"

echo
echo "=========================================="
echo -e "${GREEN}  初始化完成！${NC}"
echo "=========================================="
echo
echo "启动服务命令:"
echo "  python run.py"
echo
echo "或手动启动:"
echo "  source venv/bin/activate"
echo "  uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"
echo
echo "API 文档地址:"
echo "  http://localhost:8000/docs"
echo

# 询问是否立即启动
read -p "是否立即启动服务? (y/n): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    python run.py
fi
