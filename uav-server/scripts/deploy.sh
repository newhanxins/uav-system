#!/bin/bash

# 无人机飞行申请系统 - Linux 生产环境部署脚本

set -e

# 配置
PROJECT_NAME="uav-server"
PROJECT_DIR="/opt/$PROJECT_NAME"
SERVICE_NAME="$PROJECT_NAME"
USER="www-data"

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}==========================================${NC}"
echo -e "${BLUE}  无人机飞行申请系统 - 生产环境部署脚本${NC}"
echo -e "${BLUE}==========================================${NC}"
echo

# 检查 root 权限
if [ "$EUID" -ne 0 ]; then
    echo -e "${RED}[错误] 请使用 sudo 运行此脚本${NC}"
    exit 1
fi

# 检查系统类型
if ! command -v apt-get &> /dev/null && ! command -v yum &> /dev/null; then
    echo -e "${RED}[错误] 不支持的系统类型${NC}"
    exit 1
fi

echo -e "${GREEN}[1/8] 安装系统依赖...${NC}"
if command -v apt-get &> /dev/null; then
    apt-get update
    apt-get install -y python3 python3-pip python3-venv nginx
elif command -v yum &> /dev/null; then
    yum install -y python3 python3-pip nginx
fi

echo -e "${GREEN}[2/8] 创建项目目录...${NC}"
mkdir -p $PROJECT_DIR
mkdir -p /var/log/$PROJECT_NAME

# 如果是更新部署，备份现有数据
if [ -d "$PROJECT_DIR/venv" ]; then
    echo -e "${YELLOW}检测到已有部署，执行更新...${NC}"
    if [ -f "$PROJECT_DIR/.env" ]; then
        cp $PROJECT_DIR/.env /tmp/$PROJECT_NAME.env.bak
    fi
fi

echo -e "${GREEN}[3/8] 复制项目文件...${NC}"
# 假设当前目录是项目根目录
cp -r . $PROJECT_DIR/
cd $PROJECT_DIR

# 恢复环境变量配置
if [ -f "/tmp/$PROJECT_NAME.env.bak" ]; then
    mv /tmp/$PROJECT_NAME.env.bak $PROJECT_DIR/.env
    echo -e "${YELLOW}已恢复环境变量配置${NC}"
fi

echo -e "${GREEN}[4/8] 创建虚拟环境...${NC}"
if [ ! -d "venv" ]; then
    python3 -m venv venv
fi

source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

echo -e "${GREEN}[5/8] 配置环境变量...${NC}"
if [ ! -f ".env" ]; then
    if [ -f ".env.example" ]; then
        cp .env.example .env
        echo -e "${YELLOW}请编辑 $PROJECT_DIR/.env 配置生产环境参数${NC}"
        echo -e "${YELLOW}必须修改: SECRET_KEY, MONGODB_URL${NC}"
    fi
fi

# 设置权限
chown -R $USER:$USER $PROJECT_DIR
chmod -R 755 $PROJECT_DIR

echo -e "${GREEN}[6/8] 创建 systemd 服务...${NC}"
cat > /etc/systemd/system/$SERVICE_NAME.service << EOF
[Unit]
Description=UAV Flight Application Server
After=network.target mongod.service

[Service]
Type=simple
User=$USER
Group=$USER
WorkingDirectory=$PROJECT_DIR
Environment="PATH=$PROJECT_DIR/venv/bin"
EnvironmentFile=$PROJECT_DIR/.env
ExecStart=$PROJECT_DIR/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000
ExecReload=/bin/kill -s HUP \$MAINPID
KillMode=mixed
TimeoutStopSec=5
PrivateTmp=true
Restart=always
RestartSec=5
StandardOutput=append:/var/log/$PROJECT_NAME/access.log
StandardError=append:/var/log/$PROJECT_NAME/error.log

[Install]
WantedBy=multi-user.target
EOF

systemctl daemon-reload

echo -e "${GREEN}[7/8] 配置 Nginx...${NC}"
read -p "请输入您的域名 (直接回车跳过): " domain

if [ ! -z "$domain" ]; then
    cat > /etc/nginx/sites-available/$PROJECT_NAME << EOF
server {
    listen 80;
    server_name $domain;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
    }
}
EOF

    # 启用站点
    if [ -d "/etc/nginx/sites-enabled" ]; then
        ln -sf /etc/nginx/sites-available/$PROJECT_NAME /etc/nginx/sites-enabled/
    else
        # CentOS/RHEL
        cp /etc/nginx/sites-available/$PROJECT_NAME /etc/nginx/conf.d/
    fi

    nginx -t && systemctl restart nginx
    echo -e "${GREEN}Nginx 配置完成${NC}"
else
    echo -e "${YELLOW}跳过 Nginx 配置${NC}"
fi

echo -e "${GREEN}[8/8] 启动服务...${NC}"
systemctl enable $SERVICE_NAME
systemctl start $SERVICE_NAME

sleep 2

# 检查服务状态
if systemctl is-active --quiet $SERVICE_NAME; then
    echo
    echo -e "${GREEN}==========================================${NC}"
    echo -e "${GREEN}  部署成功！${NC}"
    echo -e "${GREEN}==========================================${NC}"
    echo
    echo "服务状态:"
    systemctl status $SERVICE_NAME --no-pager
    echo
    echo "查看日志:"
    echo "  sudo journalctl -u $SERVICE_NAME -f"
    echo
    if [ ! -z "$domain" ]; then
        echo "API 地址: http://$domain"
    else
        echo "API 地址: http://$(hostname -I | awk '{print $1}'):8000"
    fi
    echo "API 文档: http://$domain/docs"
else
    echo -e "${RED}[错误] 服务启动失败${NC}"
    echo "查看错误日志:"
    echo "  sudo journalctl -u $SERVICE_NAME -n 50"
    exit 1
fi
