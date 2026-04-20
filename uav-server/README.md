# 无人机飞行申请系统 - 服务端

基于 FastAPI + MongoDB 构建的高性能异步服务端

## 功能特性

- ✅ FastAPI 异步框架，高性能
- ✅ MongoDB 文档数据库，支持地理空间查询
- ✅ JWT 认证，安全可靠
- ✅ Beanie ODM，类型安全
- ✅ 自动 API 文档 (Swagger/ReDoc)
- ✅ 虚拟环境隔离，便于部署

## 快速开始

### 开发环境 (Windows)

```bash
cd uav-server

# 1. 初始化环境（只需执行一次）
scripts\setup.bat

# 2. 启动服务
python run.py

# 3. 查看服务状态
scripts\status.bat

# 4. 停止服务
scripts\stop.bat
```

### 生产环境 (Linux)

```bash
cd uav-server

# 1. 部署安装（只需执行一次）
sudo bash scripts/deploy.sh

# 2. 管理服务
sudo systemctl start uav-server    # 启动
sudo systemctl stop uav-server     # 停止
sudo systemctl restart uav-server  # 重启
sudo systemctl status uav-server   # 查看状态

# 或使用脚本
bash scripts/status.sh  # 查看状态
bash scripts/stop.sh    # 停止服务
```

## 详细部署文档

- [部署指南](DEPLOY.md) - 完整的开发和生产环境部署说明，包含所有命令参考
- [API接口文档](docs/api_document.md) - 接口详细说明

## 可用脚本

| 脚本 | Windows | Linux | 说明 |
|------|---------|-------|------|
| 初始化环境 | `scripts\setup.bat` | `bash scripts/setup.sh` | 创建虚拟环境、安装依赖 |
| 启动服务 | `python run.py` | `sudo systemctl start uav-server` | 启动服务端 |
| 停止服务 | `scripts\stop.bat` | `bash scripts/stop.sh` | 停止服务端 |
| 查看状态 | `scripts\status.bat` | `bash scripts/status.sh` | 检查服务、端口、数据库状态 |
| 生产部署 | - | `sudo bash scripts/deploy.sh` | 自动部署到生产环境 |

## API 文档

服务启动后，可以通过以下地址访问 API 文档：

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

## 环境要求

- Python 3.9+ (使用虚拟环境，与系统 Python 隔离)
- MongoDB 4.0+ (开发环境: Windows v4.0.28, 生产环境: Linux v4.4.29)
- Redis 7.0+ (可选，用于缓存)

> **注意**: 项目使用虚拟环境内的 Python 解释器，无论系统 Python 版本如何，都能确保环境一致性。

## 项目结构

```
uav-server/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI 应用入口
│   ├── config.py            # 配置文件
│   ├── api/
│   │   ├── __init__.py
│   │   └── v1/              # API V1 版本
│   │       ├── __init__.py  # 路由注册
│   │       ├── auth.py      # 公共认证接口
│   │       ├── app/         # 用户端接口（需用户Token）
│   │       │   ├── __init__.py
│   │       │   ├── user.py
│   │       │   ├── device.py
│   │       │   └── flight.py
│   │       └── admin/       # 后台管理接口（需管理员Token）
│   │           ├── __init__.py
│   │           ├── auth.py
│   │           ├── user.py
│   │           ├── device.py
│   │           ├── flight.py
│   │           └── statistics.py
│   ├── models/              # 数据模型（Beanie ODM）
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── user.py
│   │   ├── device.py
│   │   ├── flight_plan.py
│   │   └── ...
│   ├── schemas/             # Pydantic 模型
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── auth.py
│   │   └── user.py
│   ├── core/                # 核心组件
│   │   ├── __init__.py
│   │   └── security.py      # JWT、密码处理
│   └── db/                  # 数据库
│       ├── __init__.py
│       └── mongodb.py       # MongoDB 连接
├── docs/
│   └── api_document.md      # API 接口文档
├── scripts/                 # 脚本文件
│   ├── setup.bat/setup.sh   # 初始化环境
│   ├── status.bat/status.sh # 查看状态
│   └── stop.bat/stop.sh     # 停止服务
├── requirements.txt         # 生产依赖
├── requirements-dev.txt     # 开发依赖
├── run.py                   # 启动脚本
└── README.md
```

## 开发指南

### 添加新接口

**用户端接口**（需要用户登录）：
1. 在 `app/api/v1/app/` 下创建路由文件
2. 在 `app/schemas/` 下定义请求/响应模型
3. 在 `app/api/v1/app/__init__.py` 中注册路由

**后台管理接口**（需要管理员登录）：
1. 在 `app/api/v1/admin/` 下创建路由文件
2. 在 `app/schemas/` 下定义请求/响应模型
3. 在 `app/api/v1/admin/__init__.py` 中注册路由

**用户端认证接口**（无需登录，但属于用户端）：
1. 在 `app/api/v1/app/` 下创建 `auth.py` 路由文件
2. 在 `app/api/v1/app/__init__.py` 中注册路由

**后台管理认证接口**（无需登录，但属于后台）：
1. 在 `app/api/v1/admin/` 下创建 `auth.py` 路由文件
2. 在 `app/api/v1/admin/__init__.py` 中注册路由

### 添加新模型

1. 在 `app/models/` 下创建模型文件
2. 继承 `BaseDocument` 基类
3. 在 `app/db/mongodb.py` 中注册模型

## 测试接口

使用 curl 测试接口：

```bash
# 健康检查
curl http://localhost:8000/health

# 用户注册
curl -X POST http://localhost:8000/api/v1/app/auth/register \
  -H "Content-Type: application/json" \
  -d '{"phone":"13800138000","verifyCode":"123456","password":"password123"}'

# 用户登录
curl -X POST http://localhost:8000/api/v1/app/auth/login \
  -H "Content-Type: application/json" \
  -d '{"phone":"13800138000","password":"password123"}'

# 获取用户信息（需要Token）
curl -X GET http://localhost:8000/api/v1/app/user/info \
  -H "Authorization: Bearer <access_token>"

# 获取设备列表（需要Token）
curl -X GET http://localhost:8000/api/v1/app/device/list \
  -H "Authorization: Bearer <access_token>"
```

## 许可证

MIT License
