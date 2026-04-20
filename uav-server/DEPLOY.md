# 无人机飞行申请系统 - 部署指南

本文档详细说明如何在开发环境和生产环境中使用虚拟环境部署服务端。

## 环境要求

- Python 3.8+ (使用虚拟环境，与系统 Python 隔离)
- MongoDB 4.0+ (开发环境: Windows v4.0.28, 生产环境: Linux v4.4.29)
- Redis 7.0+ (可选)

> **注意**:
> - 项目使用虚拟环境内的 Python 解释器，与系统 Python 隔离
> - 支持 Python 3.8、3.9、3.10、3.11
> - 生产环境使用 Python 3.8.10 已验证兼容

---

## 一、开发环境部署 (Windows)

### 1. 前置检查

确保 MongoDB 和 Redis 已启动：

```bash
# 检查 MongoDB 是否运行
mongo --eval "db.version()"

# 检查 Redis 是否运行 (如有安装)
redis-cli ping
```

### 2. 部署步骤

#### 方式一：使用自动脚本（推荐）

```bash
cd uav-server

# 运行启动脚本（自动完成所有步骤）
python run.py
```

#### 方式二：手动部署

```bash
cd uav-server

# 步骤1: 创建虚拟环境
python -m venv venv

# 步骤2: 激活虚拟环境
venv\Scripts\activate

# 步骤3: 安装依赖
pip install -r requirements.txt

# 步骤4: 配置环境变量
copy .env.example .env
# 编辑 .env 文件，根据本地环境修改配置

# 步骤5: 启动服务
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 3. 开发环境常用命令

```bash
# 激活虚拟环境
venv\Scripts\activate

# 退出虚拟环境
deactivate

# 查看已安装依赖
pip list

# 更新依赖
pip install -r requirements.txt --upgrade

# 导出当前依赖
pip freeze > requirements.txt
```

---

## 二、生产环境部署 (Linux)

### 1. 前置准备

```bash
# 连接到服务器
ssh user@your-server-ip

# 检查 Python 版本
python3 --version  # 需要 3.11+

# 检查 MongoDB 版本
mongo --eval "db.version()"  # 需要 4.4+
```

### 2. 部署步骤

```bash
# 步骤1: 进入项目目录
cd /opt/uav-server  # 或您的部署目录

# 步骤2: 创建虚拟环境
python3 -m venv venv

# 步骤3: 激活虚拟环境
source venv/bin/activate

# 步骤4: 升级 pip
pip install --upgrade pip

# 步骤5: 安装生产依赖
pip install -r requirements.txt

# 步骤6: 配置环境变量
cp .env.example .env
# 编辑 .env 文件，配置生产环境参数
vim .env
```

.env 生产环境配置示例：

```env
# MongoDB 配置
MONGODB_URL=mongodb://localhost:27017/uav_db
MONGODB_DB_NAME=uav_db
MONGODB_RETRY_WRITES=true  # MongoDB 4.4+ 可以开启

# Redis 配置
REDIS_URL=redis://localhost:6379/0

# JWT 密钥（生产环境必须修改！）
SECRET_KEY=your-production-secret-key-here

# 关闭调试模式
APP_DEBUG=false
APP_ENV=production

# 服务器配置
HOST=0.0.0.0
PORT=8000
```

```bash
# 步骤7: 测试启动
uvicorn app.main:app --host 0.0.0.0 --port 8000

# 步骤8: 使用 systemd 或 supervisor 托管（推荐）
```

### 3. 使用 systemd 托管（推荐）

创建服务文件：

```bash
sudo vim /etc/systemd/system/uav-server.service
```

内容：

```ini
[Unit]
Description=UAV Flight Application Server
After=network.target mongod.service redis.service

[Service]
Type=simple
User=www-data
Group=www-data
WorkingDirectory=/opt/uav-server
Environment="PATH=/opt/uav-server/venv/bin"
EnvironmentFile=/opt/uav-server/.env
ExecStart=/opt/uav-server/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000
ExecReload=/bin/kill -s HUP $MAINPID
KillMode=mixed
TimeoutStopSec=5
PrivateTmp=true
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```

启动服务：

```bash
# 重载 systemd
sudo systemctl daemon-reload

# 启动服务
sudo systemctl start uav-server

# 设置开机自启
sudo systemctl enable uav-server

# 查看状态
sudo systemctl status uav-server

# 查看日志
sudo journalctl -u uav-server -f
```

### 4. 使用 Nginx 反向代理

```bash
sudo vim /etc/nginx/sites-available/uav-server
```

配置：

```nginx
server {
    listen 80;
    server_name api.your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

启用配置：

```bash
sudo ln -s /etc/nginx/sites-available/uav-server /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

---

## 三、虚拟环境管理

### 为什么使用虚拟环境？

1. **隔离依赖**：每个项目独立的 Python 环境，避免版本冲突
2. **便于部署**：可以精确复制环境到生产服务器
3. **权限控制**：不需要系统级 Python 权限
4. **易于清理**：删除虚拟环境即可完全移除项目依赖

### 虚拟环境目录说明

```
uav-server/
├── venv/                   # 虚拟环境目录（不要提交到Git）
│   ├── bin/               # Linux/Mac 可执行文件
│   ├── Scripts/           # Windows 可执行文件
│   ├── lib/               # Python 库
│   └── pyvenv.cfg         # 虚拟环境配置
├── .env                   # 环境变量（不要提交到Git）
├── requirements.txt       # 依赖清单
└── ...
```

### 依赖管理最佳实践

```bash
# 开发环境安装新依赖
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

pip install package-name
pip freeze > requirements.txt

# 生产环境同步依赖
source venv/bin/activate
pip install -r requirements.txt
```

---

## 四、常见问题

### Q1: 虚拟环境激活失败

**Windows:**
```bash
# 如果执行策略限制，先设置执行策略
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**Linux:**
```bash
# 确保有执行权限
chmod +x venv/bin/activate
```

### Q2: MongoDB 连接失败 / 数据库不存在

```bash
# 检查 MongoDB 状态
# Windows
net start MongoDB

# Linux
sudo systemctl status mongod
sudo systemctl start mongod

# 检查 uav_db 数据库是否存在
mongo --eval "db.getMongo().getDBNames()" --quiet

# 手动创建数据库（如需要）
mongo --eval "use uav_db"
```

**关于数据库自动创建**:
- 应用首次启动时会自动检查并创建 `uav_db` 数据库
- 所有需要的集合（users, devices, flight_plans 等）也会自动创建
- 索引会在集合创建后自动建立
- 无需手动创建数据库，只需确保 MongoDB 服务已启动

### Q3: 端口被占用

```bash
# 查找占用 8000 端口的进程
# Windows
netstat -ano | findstr :8000

# Linux
lsof -i :8000

# 修改启动端口
uvicorn app.main:app --port 8001
```

### Q4: 依赖安装失败

```bash
# 更新 pip
pip install --upgrade pip

# 使用国内镜像加速
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

# 单独安装失败依赖查看错误
pip install motor==3.1.1 --verbose
```

---

## 五、更新部署

### 代码更新流程

```bash
# 1. 进入项目目录
cd /opt/uav-server

# 2. 拉取最新代码
git pull

# 3. 激活虚拟环境
source venv/bin/activate

# 4. 更新依赖
pip install -r requirements.txt

# 5. 重启服务
sudo systemctl restart uav-server

# 6. 检查状态
sudo systemctl status uav-server
```

---

## 六、备份与恢复

### MongoDB 备份

```bash
# 备份整个数据库
mongodump --db uav_db --out /backup/mongodb/$(date +%Y%m%d)

# 恢复数据库
mongorestore --db uav_db /backup/mongodb/20240101/uav_db
```

### 虚拟环境备份

```bash
# 导出依赖清单
pip freeze > requirements.txt

# 在新环境恢复
pip install -r requirements.txt
```

---

## 附录：快速命令参考

### 虚拟环境操作

| 操作 | Windows | Linux/Mac |
|------|---------|-----------|
| 创建虚拟环境 | `python -m venv venv` | `python3 -m venv venv` |
| 激活虚拟环境 | `venv\Scripts\activate` | `source venv/bin/activate` |
| 退出虚拟环境 | `deactivate` | `deactivate` |
| 查看虚拟环境 Python 版本 | `venv\Scripts\python --version` | `venv/bin/python --version` |
| 安装依赖 | `pip install -r requirements.txt` | `pip install -r requirements.txt` |

### 服务启动/停止

| 操作 | Windows | Linux (systemd) |
|------|---------|-----------------|
| 启动服务 | `python run.py` | `sudo systemctl start uav-server` |
| 停止服务 | `Ctrl + C` | `sudo systemctl stop uav-server` |
| 重启服务 | - | `sudo systemctl restart uav-server` |
| 查看服务状态 | - | `sudo systemctl status uav-server` |
| 查看日志 | - | `sudo journalctl -u uav-server -f` |

### 端口检查

| 操作 | Windows | Linux/Mac |
|------|---------|-----------|
| 查看端口占用 | `netstat -ano \| findstr :8000` | `lsof -i :8000` 或 `netstat -tulpn \| grep 8000` |
| 查看所有监听端口 | `netstat -an` | `ss -tulpn` |
| 结束占用进程 | `taskkill /PID <PID> /F` | `kill -9 <PID>` |

### MongoDB 管理

| 操作 | Windows | Linux |
|------|---------|-------|
| 启动 MongoDB | `net start MongoDB` | `sudo systemctl start mongod` |
| 停止 MongoDB | `net stop MongoDB` | `sudo systemctl stop mongod` |
| 查看 MongoDB 状态 | `net start \| findstr MongoDB` | `sudo systemctl status mongod` |
| 连接 MongoDB | `mongo` 或 `mongosh` | `mongo` 或 `mongosh` |
| 检查 MongoDB 版本 | `mongo --eval "db.version()"` | `mongo --eval "db.version()"` |
| 查看所有数据库 | `mongo --eval "show dbs"` | `mongo --eval "show dbs"` |
| 查看 uav_db 是否存在 | `mongo --eval "db.getMongo().getDBNames()"` | `mongo --eval "db.getMongo().getDBNames()"` |

### Redis 管理 (如已安装)

| 操作 | Windows | Linux |
|------|---------|-------|
| 启动 Redis | `redis-server` | `sudo systemctl start redis` |
| 停止 Redis | `redis-cli shutdown` | `sudo systemctl stop redis` |
| 查看 Redis 状态 | `redis-cli ping` | `sudo systemctl status redis` |

### 数据库操作

```bash
# 进入 MongoDB shell
mongo

# 查看所有数据库
> show dbs

# 切换到 uav_db 数据库（如果不存在会自动创建）
> use uav_db

# 查看所有集合
> show collections

# 查看集合中的文档数量
> db.users.countDocuments()
> db.devices.countDocuments()
> db.flight_plans.countDocuments()

# 查看用户集合中的数据
> db.users.find().pretty()

# 退出 MongoDB shell
> exit
```
| 启动服务 | `python run.py` | `python3 run.py` |
| 查看日志 | - | `sudo journalctl -u uav-server -f` |
