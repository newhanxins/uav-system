# 无人机飞行申请系统 - 开发环境搭建指南

本文档记录开发环境所需工具、版本要求及启动步骤。

---

## 一、环境要求

### 基础工具

| 工具 | 最低版本 | 推荐版本 | 用途 | 安装状态 |
|------|---------|---------|------|---------|
| Python | 3.8 | 3.9.13 | 服务端运行 | ✅ 已安装 |
| Node.js | 16 | 18+ | 前端构建 | 需确认版本 |
| MongoDB | 4.0 | 4.0.28 | 数据库 | ✅ 已安装 |
| Redis | - | 7.0+ | 缓存（可选） | 可选安装 |
| Git | - | 最新 | 版本控制 | 推荐安装 |

### 确认已安装环境

```bash
# 检查 Python 版本
python --version
# 预期输出: Python 3.9.13

# 检查 Node.js 版本
node --version
# 预期输出: v16.x.x 或更高

# 检查 MongoDB 版本
mongo --eval "db.version()"
# 预期输出: 4.0.28

# 检查 Redis（如已安装）
redis-cli ping
# 预期输出: PONG
```

---

## 二、项目结构

```
uav-system/
├── uav-server/          # 服务端 (FastAPI + MongoDB)
│   ├── venv/           # Python 虚拟环境
│   ├── app/            # 应用代码
│   ├── requirements.txt # 依赖清单
│   └── run.py          # 启动脚本
├── uav-h5/             # H5 前端 (Vue3 + Vant)
│   ├── node_modules/   # npm 依赖
│   ├── src/            # 源代码
│   └── package.json    # 依赖配置
├── uav-admin/          # 管理后台 (Vue3 + Element Plus)
│   ├── node_modules/   # npm 依赖
│   ├── src/            # 源代码
│   └── package.json    # 依赖配置
└── DEVELOPMENT.md      # 本文件
```

---

## 三、初始化安装步骤

### 1. 服务端初始化

```bash
# 进入服务端目录
cd uav-server

# 创建虚拟环境（使用 Python 3.9.13）
python -m venv venv

# 激活虚拟环境
venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux/Mac

# 安装生产依赖
pip install -r requirements.txt

# 如需开发调试，安装开发依赖（可选）
pip install -r requirements-dev.txt

# 配置环境变量
copy .env.example .env       # Windows
cp .env.example .env         # Linux/Mac

# 编辑 .env 文件，配置本地数据库连接
```

### 2. H5 前端初始化

```bash
# 进入 H5 目录
cd uav-h5

# 安装依赖（需要 Node.js 16+）
npm install

# 或如果使用 yarn
yarn install
```

### 3. 管理后台初始化

```bash
# 进入管理后台目录
cd uav-admin

# 安装依赖
npm install

# 或如果使用 yarn
yarn install
```

---

## 四、日常开发启动步骤

### 启动顺序

```bash
# ========== 第 1 步：启动数据库 ==========
# Windows
net start MongoDB

# 检查 MongoDB 是否运行
mongo --eval "db.version()"

# ========== 第 2 步：启动服务端 ==========
cd uav-server

# 激活虚拟环境
venv\Scripts\activate

# 启动服务（端口 8000）
python run.py

# 或使用 uvicorn 直接启动
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# ========== 第 3 步：启动 H5 前端 ==========
cd uav-h5

# 启动开发服务器（端口 5173）
npm run dev

# ========== 第 4 步：启动管理后台 ==========
cd uav-admin

# 启动开发服务器（端口 5174）
npm run dev
```

### 访问地址

| 服务 | 地址 | 说明 |
|------|------|------|
| API 文档 | http://localhost:8000/docs | Swagger UI |
| API 文档 | http://localhost:8000/redoc | ReDoc |
| H5 页面 | http://localhost:5173 | 移动端用户端 |
| 管理后台 | http://localhost:5174 | 管理员后台 |

---

## 五、常用命令速查

### 服务端命令

```bash
cd uav-server

# 激活虚拟环境
venv\Scripts\activate

# 退出虚拟环境
deactivate

# 安装新依赖
pip install package-name

# 导出依赖
pip freeze > requirements.txt

# 查看已安装依赖
pip list

# 运行测试
pytest

# 代码格式化
black app/
isort app/

# 类型检查
mypy app/
```

### H5 前端命令

```bash
cd uav-h5

# 启动开发服务器
npm run dev

# 构建生产环境
npm run build

# 代码检查
npm run lint

# 代码格式化
npm run format
```

### 管理后台命令

```bash
cd uav-admin

# 启动开发服务器
npm run dev

# 构建生产环境
npm run build

# 代码检查
npm run lint
```

---

## 六、开发规范

### 代码风格

- **Python**: 使用 Black 格式化，遵循 PEP 8
- **Vue**: 使用 ESLint + Prettier 格式化
- **Git 提交**: 使用清晰的提交信息

### 分支管理

```bash
# 主分支
main        # 生产环境代码

# 开发分支
develop     # 开发环境代码

# 功能分支
feature/xxx # 新功能
bugfix/xxx  # Bug 修复
```

### 提交信息规范

```
feat: 添加新功能
fix: 修复 Bug
docs: 更新文档
style: 代码格式调整
refactor: 代码重构
test: 添加测试
chore: 构建过程或辅助工具的变动
```

---

## 七、常见问题

### Q1: 虚拟环境激活失败

```bash
# Windows PowerShell 执行策略问题
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# 然后重新激活
venv\Scripts\activate
```

### Q2: MongoDB 连接失败

```bash
# 检查 MongoDB 服务状态
net start MongoDB          # Windows
sudo systemctl status mongod  # Linux

# 手动启动 MongoDB
net start MongoDB          # Windows
sudo systemctl start mongod   # Linux
```

### Q3: 端口被占用

```bash
# 查看端口占用
netstat -ano | findstr :8000    # Windows
lsof -i :8000                   # Linux/Mac

# 结束占用进程
taskkill /PID <PID> /F          # Windows
kill -9 <PID>                   # Linux/Mac
```

### Q4: npm 安装失败

```bash
# 清除缓存
npm cache clean --force

# 使用淘宝镜像加速
npm config set registry https://registry.npmmirror.com

# 重新安装
npm install
```

---

## 八、推荐工具

### IDE

- **VS Code** (推荐)
  - Python 插件
  - Vue Language Features
  - ESLint
  - Prettier
  - GitLens

### API 测试

- Postman
- Insomnia
- 或直接使用 Swagger UI: http://localhost:8000/docs

### 数据库管理

- MongoDB Compass (MongoDB 官方 GUI)
- Robo 3T

### Git 客户端

- Git Bash
- TortoiseGit
- 或 VS Code 内置 Git

---

## 九、环境变量配置

复制 `.env.example` 为 `.env`，根据环境修改：

```env
# 开发环境配置示例
APP_DEBUG=true
APP_ENV=development

# MongoDB 本地连接
MONGODB_URL=mongodb://localhost:27017/uav_db
MONGODB_DB_NAME=uav_db

# Redis（可选）
REDIS_URL=redis://localhost:6379/0

# JWT 密钥（开发环境可保持默认）
SECRET_KEY=your-super-secret-key-change-this-in-production

# CORS 允许前端地址
CORS_ALLOW_ORIGINS=http://localhost:3000,http://localhost:5173,http://localhost:5174
```

---

## 十、联系与支持

- 项目文档: [DEPLOY.md](DEPLOY.md)
- API 文档: http://localhost:8000/docs
- 问题反馈: [项目 Issues]

---

*最后更新: 2026-04-17*
