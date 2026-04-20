# 无人机飞行申请系统 - H5端

基于 Vue 3 + TypeScript + Vite + Vant 开发的移动端应用。

## 功能特性

- 用户登录/注册（短信验证码）
- 实名认证
- 无人机设备管理
- 飞行计划申请
- 飞行激活码获取
- 个人中心

## 技术栈

- Vue 3.4
- TypeScript 5.4
- Vite 5.2
- Vant 4.8
- Pinia 2.1
- Vue Router 4.3
- Axios
- Dayjs

## 项目结构

```
uav-h5/
├── src/
│   ├── api/           # API接口
│   ├── assets/        # 静态资源
│   ├── components/    # 公共组件
│   ├── router/        # 路由配置
│   ├── stores/        # Pinia状态管理
│   ├── types/         # TypeScript类型定义
│   ├── utils/         # 工具函数
│   ├── views/         # 页面视图
│   ├── App.vue        # 根组件
│   └── main.ts        # 入口文件
├── public/            # 公共资源
├── index.html         # HTML模板
├── package.json       # 项目依赖
├── tsconfig.json      # TypeScript配置
└── vite.config.ts     # Vite配置
```

## 开发环境

```bash
# 安装依赖
npm install

# 启动开发服务器
npm run dev

# 构建生产环境
npm run build

# 代码检查
npm run lint
```

## 环境变量

| 变量名 | 说明 | 默认值 |
|--------|------|--------|
| VITE_API_BASE_URL | API基础地址 | /api |
| VITE_APP_TITLE | 应用标题 | 无人机飞行申请系统 |
| VITE_ENABLE_MOCK | 是否启用Mock | false |
| VITE_ENABLE_LOG | 是否启用日志 | true |

## 浏览器支持

- iOS Safari >= 10
- Android Chrome >= 60
- 微信内置浏览器
