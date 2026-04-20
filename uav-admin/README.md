# 无人机飞行申请系统 - 管理后台

基于 Vue 3 + TypeScript + Vite + Element Plus 开发的管理后台系统。

## 功能特性

- 数据概览仪表盘
- 用户管理（实名认证审核）
- 设备管理
- 飞行计划审核
- 系统设置

## 技术栈

- Vue 3.4
- TypeScript 5.4
- Vite 5.2
- Element Plus 2.6
- Pinia 2.1
- Vue Router 4.3
- ECharts 5.5
- Axios
- Dayjs

## 项目结构

```
uav-admin/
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
├── package.json
├── vite.config.ts
├── tsconfig.json
└── README.md
```

## 开发环境

```bash
# 安装依赖
npm install

# 启动开发服务器
npm run dev

# 构建生产环境
npm run build
```

## 默认账号

- 用户名: admin
- 密码: admin123
