# 无人机飞行申请系统 - 项目目录结构

## 项目总体结构

```
uav-flight-system/
├── uav-server/                 # 服务端 (FastAPI + MongoDB)
├── uav-h5/                     # H5用户端 (Vue3 + Vant)
├── uav-admin/                  # Web管理端 (Vue3 + Element Plus)
├── docker-compose.yml          # 容器编排配置
├── README.md                   # 项目说明
└── .gitignore                  # Git忽略配置
```

---

## 一、服务端项目结构 (uav-server)

```
uav-server/
├── app/
│   ├── __init__.py
│   ├── main.py                          # FastAPI应用入口
│   ├── config.py                        # 全局配置
│   ├── constants.py                     # 常量定义
│   ├── exceptions.py                    # 自定义异常
│   │
│   ├── api/                             # API路由层
│   │   ├── __init__.py
│   │   ├── deps.py                      # 依赖注入
│   │   └── v1/                          # API版本1
│   │       ├── __init__.py
│   │       ├── auth.py                  # 认证相关接口
│   │       ├── user.py                  # 用户相关接口
│   │       ├── device.py                # 设备相关接口
│   │       ├── flight_plan.py           # 飞行计划接口
│   │       ├── activation.py            # 激活码接口
│   │       ├── upload.py                # 文件上传接口
│   │       └── admin/                   # 后台管理接口
│   │           ├── __init__.py
│   │           ├── dashboard.py         # 数据概览
│   │           ├── user_manage.py       # 用户管理
│   │           ├── device_manage.py     # 设备管理
│   │           ├── flight_manage.py     # 飞行计划管理
│   │           ├── zone_manage.py       # 空域管理
│   │           └── system_config.py     # 系统配置
│   │
│   ├── core/                            # 核心组件
│   │   ├── __init__.py
│   │   ├── security.py                  # 安全相关 (JWT, 密码)
│   │   ├── middleware.py                # 中间件
│   │   ├── events.py                    # 生命周期事件
│   │   └── logging.py                   # 日志配置
│   │
│   ├── models/                          # 数据模型 (Beanie Documents)
│   │   ├── __init__.py
│   │   ├── base.py                      # 基础模型
│   │   ├── user.py                      # 用户模型
│   │   ├── user_realname.py             # 实名认证模型
│   │   ├── device.py                    # 设备模型
│   │   ├── flight_plan.py               # 飞行计划模型
│   │   ├── activation.py                # 激活码模型
│   │   ├── fly_zone.py                  # 禁飞区模型
│   │   ├── audit_log.py                 # 审计日志模型
│   │   └── admin.py                     # 管理员模型
│   │
│   ├── schemas/                         # Pydantic模型 (DTO)
│   │   ├── __init__.py
│   │   ├── base.py                      # 基础Schema
│   │   ├── auth.py                      # 认证相关Schema
│   │   ├── user.py                      # 用户相关Schema
│   │   ├── device.py                    # 设备相关Schema
│   │   ├── flight_plan.py               # 飞行计划Schema
│   │   ├── activation.py                # 激活码Schema
│   │   ├── geo.py                       # 地理信息Schema
│   │   └── admin.py                     # 后台管理Schema
│   │
│   ├── services/                        # 业务逻辑层
│   │   ├── __init__.py
│   │   ├── auth_service.py              # 认证服务
│   │   ├── user_service.py              # 用户服务
│   │   ├── device_service.py            # 设备服务
│   │   ├── flight_plan_service.py       # 飞行计划服务
│   │   ├── activation_service.py        # 激活码服务
│   │   ├── geo_service.py               # 地理空间服务
│   │   ├── uom_service.py               # UOM对接服务
│   │   ├── notify_service.py            # 通知服务
│   │   ├── file_service.py              # 文件服务
│   │   └── admin_service.py             # 后台服务
│   │
│   ├── repositories/                    # 数据访问层
│   │   ├── __init__.py
│   │   ├── base.py                      # 基础仓库
│   │   ├── user_repo.py                 # 用户仓库
│   │   ├── device_repo.py               # 设备仓库
│   │   ├── flight_plan_repo.py          # 飞行计划仓库
│   │   └── activation_repo.py           # 激活码仓库
│   │
│   ├── db/                              # 数据库相关
│   │   ├── __init__.py
│   │   ├── mongodb.py                   # MongoDB连接管理
│   │   ├── redis.py                     # Redis连接管理
│   │   └── migrations/                  # 数据库迁移
│   │       └── __init__.py
│   │
│   ├── utils/                           # 工具函数
│   │   ├── __init__.py
│   │   ├── datetime_util.py             # 时间工具
│   │   ├── string_util.py               # 字符串工具
│   │   ├── geo_util.py                  # 地理计算工具
│   │   ├── id_generator.py              # ID生成器
│   │   ├── sms_sender.py                # 短信发送
│   │   └── validators.py                # 自定义验证器
│   │
│   └── tasks/                           # 异步任务
│       ├── __init__.py
│       ├── celery_app.py                # Celery应用
│       ├── uom_tasks.py                 # UOM同步任务
│       └── notify_tasks.py              # 通知任务
│
├── tests/                               # 测试目录
│   ├── __init__.py
│   ├── conftest.py                      # pytest配置
│   ├── unit/                            # 单元测试
│   │   ├── __init__.py
│   │   ├── test_auth.py
│   │   ├── test_user.py
│   │   └── test_flight_plan.py
│   ├── integration/                     # 集成测试
│   │   ├── __init__.py
│   │   └── test_api.py
│   └── fixtures/                        # 测试数据
│       ├── __init__.py
│       └── data.py
│
├── alembic/                             # 数据库迁移配置
│   ├── versions/
│   ├── env.py
│   └── script.py.mako
│
├── docs/                                # 文档目录
│   ├── api/                             # API文档
│   ├── deployment/                      # 部署文档
│   └── development/                     # 开发文档
│
├── scripts/                             # 脚本目录
│   ├── init_db.py                       # 初始化数据库
│   ├── create_admin.py                  # 创建管理员
│   └── generate_fake_data.py            # 生成测试数据
│
├── logs/                                # 日志目录
│   └── .gitkeep
│
├── uploads/                             # 上传文件目录
│   └── .gitkeep
│
├── .env                                 # 环境变量
├── .env.example                         # 环境变量示例
├── .gitignore
├── Dockerfile                           # Docker构建文件
├── docker-compose.yml                   # 本地开发编排
├── pytest.ini                           # pytest配置
├── requirements.txt                     # 生产依赖
├── requirements-dev.txt                 # 开发依赖
└── README.md                            # 项目说明
```

### 服务端关键文件说明

#### app/main.py - FastAPI应用入口
```python
# 主要功能：
# - 创建FastAPI应用实例
# - 配置中间件 (CORS、日志、异常处理)
# - 注册路由
# - 配置Swagger文档
# - 启动/关闭事件处理
```

#### app/config.py - 配置管理
```python
# 主要配置项：
# - MongoDB连接配置
# - Redis连接配置
# - JWT密钥和过期时间
# - 短信服务配置
# - 文件存储配置
# - UOM系统对接配置
```

#### app/api/v1/ - API路由
```
所有接口自动集成Swagger文档，访问地址：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- OpenAPI JSON: http://localhost:8000/openapi.json
```

---

## 二、H5用户端项目结构 (uav-h5)

```
uav-h5/
├── public/                              # 静态资源
│   ├── favicon.ico
│   ├── index.html
│   └── static/                          # 无需处理的静态资源
│       └── images/
│
├── src/
│   ├── main.ts                          # 应用入口
│   ├── App.vue                          # 根组件
│   ├── env.d.ts                         # 环境变量类型
│   │
│   ├── api/                             # API接口
│   │   ├── index.ts                     # axios实例配置
│   │   ├── types.ts                     # 接口类型定义
│   │   ├── auth.ts                      # 认证相关接口
│   │   ├── user.ts                      # 用户相关接口
│   │   ├── device.ts                    # 设备相关接口
│   │   ├── flight.ts                    # 飞行计划接口
│   │   └── upload.ts                    # 文件上传接口
│   │
│   ├── assets/                          # 资源文件
│   │   ├── styles/                      # 全局样式
│   │   │   ├── variables.less           # 样式变量
│   │   │   ├── mixins.less              # 样式混入
│   │   │   └── index.less               # 样式入口
│   │   ├── icons/                       # 图标资源
│   │   └── images/                      # 图片资源
│   │
│   ├── components/                      # 公共组件
│   │   ├── BaseMap/                     # 地图基础组件
│   │   │   ├── index.vue
│   │   │   └── types.ts
│   │   ├── FlightAreaPicker/            # 飞行区域选择器
│   │   │   ├── index.vue
│   │   │   └── utils.ts
│   │   ├── DateTimePicker/              # 日期时间选择器
│   │   │   └── index.vue
│   │   ├── DeviceSelector/              # 设备选择器
│   │   │   └── index.vue
│   │   ├── ActivationCode/              # 激活码展示
│   │   │   └── index.vue
│   │   ├── StatusBadge/                 # 状态标签
│   │   │   └── index.vue
│   │   ├── EmptyState/                  # 空状态
│   │   │   └── index.vue
│   │   ├── LoadingOverlay/              # 加载遮罩
│   │   │   └── index.vue
│   │   └── index.ts                     # 组件统一导出
│   │
│   ├── composables/                     # 组合式函数
│   │   ├── useAuth.ts                   # 认证相关
│   │   ├── useUser.ts                   # 用户相关
│   │   ├── useDevice.ts                 # 设备相关
│   │   ├── useFlight.ts                 # 飞行计划相关
│   │   ├── useMap.ts                    # 地图相关
│   │   ├── useLoading.ts                # 加载状态
│   │   └── useNotify.ts                 # 消息通知
│   │
│   ├── layouts/                         # 布局组件
│   │   ├── default.vue                  # 默认布局
│   │   ├── blank.vue                    # 空白布局
│   │   └── components/                  # 布局子组件
│   │       ├── TabBar.vue               # 底部导航
│   │       └── NavBar.vue               # 顶部导航
│   │
│   ├── router/                          # 路由配置
│   │   ├── index.ts                     # 路由入口
│   │   ├── routes.ts                    # 路由定义
│   │   ├── guards.ts                    # 路由守卫
│   │   └── modules/                     # 路由模块
│   │       ├── auth.ts                  # 认证路由
│   │       ├── user.ts                  # 用户路由
│   │       ├── device.ts                # 设备路由
│   │       └── flight.ts                # 飞行计划路由
│   │
│   ├── stores/                          # Pinia状态管理
│   │   ├── index.ts                     # Store入口
│   │   ├── modules/
│   │   │   ├── user.ts                  # 用户状态
│   │   │   ├── device.ts                # 设备状态
│   │   │   ├── flight.ts                # 飞行计划状态
│   │   │   └── app.ts                   # 应用状态
│   │   └── plugins/
│   │       └── persist.ts               # 持久化插件
│   │
│   ├── utils/                           # 工具函数
│   │   ├── index.ts                     # 工具入口
│   │   ├── request.ts                   # HTTP请求封装
│   │   ├── storage.ts                   # 本地存储封装
│   │   ├── validate.ts                  # 表单验证
│   │   ├── geo.ts                       # 地理计算
│   │   ├── date.ts                      # 日期处理
│   │   └── constants.ts                 # 常量定义
│   │
│   ├── views/                           # 页面视图
│   │   ├── login/                       # 登录相关
│   │   │   ├── index.vue                # 登录页
│   │   │   ├── register.vue             # 注册页
│   │   │   └── forgot-password.vue      # 找回密码
│   │   │
│   │   ├── home/                        # 首页
│   │   │   └── index.vue
│   │   │
│   │   ├── user/                        # 用户中心
│   │   │   ├── index.vue                # 个人中心
│   │   │   ├── profile.vue              # 个人信息
│   │   │   ├── realname.vue             # 实名认证
│   │   │   └── settings.vue             # 设置
│   │   │
│   │   ├── device/                      # 设备管理
│   │   │   ├── list.vue                 # 设备列表
│   │   │   ├── add.vue                  # 添加设备
│   │   │   ├── detail.vue               # 设备详情
│   │   │   └── edit.vue                 # 编辑设备
│   │   │
│   │   ├── flight/                      # 飞行计划
│   │   │   ├── plan/                    # 计划管理
│   │   │   │   ├── list.vue             # 计划列表
│   │   │   │   ├── create.vue           # 创建计划
│   │   │   │   ├── detail.vue           # 计划详情
│   │   │   │   └── edit.vue             # 编辑计划
│   │   │   └── activation/              # 激活相关
│   │   │       ├── code.vue             # 激活码页面
│   │   │       └── success.vue          # 激活成功
│   │   │
│   │   └── message/                     # 消息中心
│   │       └── index.vue
│   │
│   └── types/                           # TypeScript类型
│       ├── index.ts
│       ├── user.ts
│       ├── device.ts
│       ├── flight.ts
│       └── geo.ts
│
├── .env                                 # 环境变量
├── .env.development                     # 开发环境变量
├── .env.production                      # 生产环境变量
├── .eslintrc.cjs                        # ESLint配置
├── .prettierrc                          # Prettier配置
├── .gitignore
├── index.html                           # HTML模板
├── package.json                         # 依赖配置
├── tsconfig.json                        # TypeScript配置
├── vite.config.ts                       # Vite配置
└── README.md                            # 项目说明
```

### H5端关键技术点

#### 响应式适配方案
```typescript
// 使用Viewport + Flexible方案
// 设计稿宽度: 375px
// 1rem = 37.5px (在375px屏幕下)
```

#### 地图集成
```typescript
// 使用Leaflet + 高德/天地图瓦片
// 支持飞行区域绘制 (圆形、多边形)
// 支持禁飞区显示
```

---

## 三、Web管理端项目结构 (uav-admin)

```
uav-admin/
├── public/                              # 静态资源
│   ├── favicon.ico
│   └── index.html
│
├── src/
│   ├── main.ts                          # 应用入口
│   ├── App.vue                          # 根组件
│   ├── env.d.ts                         # 环境变量类型
│   │
│   ├── api/                             # API接口
│   │   ├── index.ts                     # axios配置
│   │   ├── types.ts                     # 接口类型
│   │   ├── auth.ts                      # 认证接口
│   │   ├── dashboard.ts                 # 数据概览
│   │   ├── user.ts                      # 用户管理
│   │   ├── device.ts                    # 设备管理
│   │   ├── flight.ts                    # 飞行计划管理
│   │   ├── zone.ts                      # 空域管理
│   │   └── system.ts                    # 系统配置
│   │
│   ├── assets/                          # 资源文件
│   │   ├── styles/                      # 全局样式
│   │   │   ├── variables.scss           # 样式变量
│   │   │   ├── mixins.scss              # 样式混入
│   │   │   ├── element-override.scss    # Element样式覆盖
│   │   │   └── index.scss               # 样式入口
│   │   ├── icons/                       # SVG图标
│   │   │   └── index.ts                 # 图标注册
│   │   └── images/                      # 图片资源
│   │
│   ├── components/                      # 公共组件
│   │   ├── common/                      # 通用组件
│   │   │   ├── SvgIcon.vue              # SVG图标组件
│   │   │   ├── Pagination.vue           # 分页组件
│   │   │   ├── SearchForm.vue           # 搜索表单
│   │   │   └── DataTable.vue            # 数据表格
│   │   ├── business/                    # 业务组件
│   │   │   ├── UserInfo.vue             # 用户信息展示
│   │   │   ├── DeviceInfo.vue           # 设备信息展示
│   │   │   ├── FlightMap.vue            # 飞行地图
│   │   │   ├── ZoneEditor.vue           # 空域编辑器
│   │   │   └── AuditForm.vue            # 审核表单
│   │   └── index.ts                     # 组件导出
│   │
│   ├── composables/                     # 组合式函数
│   │   ├── useTable.ts                  # 表格逻辑
│   │   ├── useForm.ts                   # 表单逻辑
│   │   ├── useDialog.ts                 # 弹窗逻辑
│   │   ├── usePermission.ts             # 权限逻辑
│   │   └── useEcharts.ts                # 图表逻辑
│   │
│   ├── directives/                      # 自定义指令
│   │   ├── permission.ts                # 权限指令
│   │   └── index.ts
│   │
│   ├── layouts/                         # 布局组件
│   │   ├── index.vue                    # 主布局
│   │   ├── components/                  # 布局子组件
│   │   │   ├── Sidebar/                 # 侧边栏
│   │   │   │   ├── index.vue
│   │   │   │   ├── Logo.vue
│   │   │   │   └── Menu.vue
│   │   │   ├── Navbar.vue               # 顶部导航
│   │   │   ├── TagsView.vue             # 标签页
│   │   │   └── AppMain.vue              # 主内容区
│   │   └── index.ts
│   │
│   ├── router/                          # 路由配置
│   │   ├── index.ts                     # 路由入口
│   │   ├── routes.ts                    # 基础路由
│   │   ├── guards.ts                    # 路由守卫
│   │   └── modules/                     # 动态路由模块
│   │       ├── dashboard.ts             # 数据概览
│   │       ├── user.ts                  # 用户管理
│   │       ├── device.ts                # 设备管理
│   │       ├── flight.ts                # 飞行计划
│   │       ├── zone.ts                  # 空域管理
│   │       └── system.ts                # 系统配置
│   │
│   ├── stores/                          # Pinia状态管理
│   │   ├── index.ts
│   │   ├── modules/
│   │   │   ├── user.ts                  # 管理员信息
│   │   │   ├── permission.ts            # 权限路由
│   │   │   ├── app.ts                   # 应用配置
│   │   │   └── tagsView.ts              # 标签页状态
│   │   └── plugins/
│   │       └── persist.ts
│   │
│   ├── utils/                           # 工具函数
│   │   ├── index.ts
│   │   ├── request.ts                   # HTTP请求
│   │   ├── auth.ts                      # 认证工具
│   │   ├── validate.ts                  # 表单验证
│   │   ├── download.ts                  # 文件下载
│   │   └── constants.ts                 # 常量
│   │
│   ├── views/                           # 页面视图
│   │   ├── login/                       # 登录页
│   │   │   └── index.vue
│   │   │
│   │   ├── dashboard/                   # 数据概览
│   │   │   ├── index.vue                # 仪表盘
│   │   │   ├── components/              # 图表组件
│   │   │   │   ├── UserChart.vue
│   │   │   │   ├── DeviceChart.vue
│   │   │   │   ├── FlightChart.vue
│   │   │   │   └── StatCards.vue
│   │   │   └── utils/
│   │   │       └── chartOptions.ts      # 图表配置
│   │   │
│   │   ├── user/                        # 用户管理
│   │   │   ├── list.vue                 # 用户列表
│   │   │   ├── detail.vue               # 用户详情
│   │   │   └── realname-audit.vue       # 实名审核
│   │   │
│   │   ├── device/                      # 设备管理
│   │   │   ├── list.vue                 # 设备列表
│   │   │   └── detail.vue               # 设备详情
│   │   │
│   │   ├── flight/                      # 飞行计划管理
│   │   │   ├── list.vue                 # 计划列表
│   │   │   ├── detail.vue               # 计划详情
│   │   │   └── audit.vue                # 计划审核
│   │   │
│   │   ├── zone/                        # 空域管理
│   │   │   ├── list.vue                 # 区域列表
│   │   │   ├── create.vue               # 创建区域
│   │   │   └── edit.vue                 # 编辑区域
│   │   │
│   │   └── system/                      # 系统配置
│   │       ├── config.vue               # 参数配置
│   │       ├── sms-template.vue         # 短信模板
│   │       └── audit-rule.vue           # 审批规则
│   │
│   └── types/                           # TypeScript类型
│       ├── index.ts
│       ├── api.ts
│       ├── user.ts
│       ├── route.ts
│       └── component.ts
│
├── .env
├── .env.development
├── .env.production
├── .eslintrc.cjs
├── .prettierrc
├── .gitignore
├── index.html
├── package.json
├── tsconfig.json
├── vite.config.ts
├── auto-imports.d.ts                    # 自动导入类型
├── components.d.ts                      # 组件类型
└── README.md
```

### 管理端特色功能

#### 权限控制
```typescript
// 基于RBAC的权限控制
// 支持菜单权限和按钮权限
// 使用自定义指令 v-permission
```

#### 数据可视化
```typescript
// 使用ECharts进行数据可视化
// 用户增长趋势图
// 设备分布图
// 飞行计划统计图
```

---

## 四、Docker Compose配置

```yaml
# docker-compose.yml
version: '3.8'

services:
  # MongoDB
  mongodb:
    image: mongo:7.0
    container_name: uav-mongodb
    restart: always
    environment:
      MONGO_INITDB_ROOT_USERNAME: admin
      MONGO_INITDB_ROOT_PASSWORD: password
      MONGO_INITDB_DATABASE: uav_db
    ports:
      - "27017:27017"
    volumes:
      - mongodb_data:/data/db
    networks:
      - uav-network

  # Redis
  redis:
    image: redis:7-alpine
    container_name: uav-redis
    restart: always
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    networks:
      - uav-network

  # RabbitMQ
  rabbitmq:
    image: rabbitmq:3-management
    container_name: uav-rabbitmq
    restart: always
    ports:
      - "5672:5672"
      - "15672:15672"
    environment:
      RABBITMQ_DEFAULT_USER: admin
      RABBITMQ_DEFAULT_PASS: password
    volumes:
      - rabbitmq_data:/var/lib/rabbitmq
    networks:
      - uav-network

  # MinIO
  minio:
    image: minio/minio:latest
    container_name: uav-minio
    restart: always
    ports:
      - "9000:9000"
      - "9001:9001"
    environment:
      MINIO_ROOT_USER: minioadmin
      MINIO_ROOT_PASSWORD: minioadmin
    command: server /data --console-address ":9001"
    volumes:
      - minio_data:/data
    networks:
      - uav-network

  # 后端服务
  server:
    build:
      context: ./uav-server
      dockerfile: Dockerfile
    container_name: uav-server
    restart: always
    ports:
      - "8000:8000"
    environment:
      - MONGODB_URL=mongodb://admin:password@mongodb:27017/uav_db
      - REDIS_URL=redis://redis:6379/0
      - RABBITMQ_URL=amqp://admin:password@rabbitmq:5672/
    depends_on:
      - mongodb
      - redis
      - rabbitmq
    volumes:
      - ./uav-server/uploads:/app/uploads
    networks:
      - uav-network

  # H5前端
  h5:
    build:
      context: ./uav-h5
      dockerfile: Dockerfile
    container_name: uav-h5
    restart: always
    ports:
      - "80:80"
    depends_on:
      - server
    networks:
      - uav-network

  # 管理端前端
  admin:
    build:
      context: ./uav-admin
      dockerfile: Dockerfile
    container_name: uav-admin
    restart: always
    ports:
      - "8080:80"
    depends_on:
      - server
    networks:
      - uav-network

volumes:
  mongodb_data:
  redis_data:
  rabbitmq_data:
  minio_data:

networks:
  uav-network:
    driver: bridge
```

---

## 五、API文档访问方式

### 开发环境
```
服务端启动后，自动提供以下API文档：

1. Swagger UI (交互式文档)
   URL: http://localhost:8000/docs
   
2. ReDoc (美观的静态文档)
   URL: http://localhost:8000/redoc
   
3. OpenAPI JSON (原始Schema)
   URL: http://localhost:8000/openapi.json
```

### 文档特性
- 自动从Pydantic模型生成请求/响应Schema
- 自动从代码注释生成接口说明
- 支持接口在线调试
- 支持Bearer Token认证
- 支持文件上传测试

### 接口分组
```
- 认证模块: /api/v1/auth/**
- 用户模块: /api/v1/user/**
- 设备模块: /api/v1/device/**
- 飞行计划: /api/v1/flight/**
- 激活码: /api/v1/activation/**
- 后台管理: /api/v1/admin/**
```

---

## 六、项目启动命令

### 服务端
```bash
cd uav-server

# 安装依赖
pip install -r requirements.txt

# 开发模式启动 (带热重载)
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 生产模式启动
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### H5端
```bash
cd uav-h5

# 安装依赖
npm install

# 开发模式
npm run dev

# 构建
npm run build
```

### 管理端
```bash
cd uav-admin

# 安装依赖
npm install

# 开发模式
npm run dev

# 构建
npm run build
```

### Docker一键启动
```bash
# 启动所有服务
docker-compose up -d

# 查看日志
docker-compose logs -f

# 停止服务
docker-compose down
```
