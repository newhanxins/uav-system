# 无人机飞行申请系统 - API 接口文档

> 版本: v1.0.0  
> 生成日期: 2026-04-17  
> 基础URL: `http://localhost:8000/api/v1`

---

## 目录

1. [项目结构](#项目结构)
2. [通用说明](#通用说明)
3. [认证模块](#认证模块)
4. [用户模块](#用户模块)
5. [设备模块](#设备模块)
6. [飞行计划模块](#飞行计划模块)
7. [激活码模块](#激活码模块)
8. [后台管理模块](#后台管理模块)
9. [错误码说明](#错误码说明)

---

## 项目结构

### 接口路由设计

```
/api/v1
├── /app               # 用户端模块
│   ├── /auth          # 用户认证（无需登录）
│   │   ├── POST /sms/send           # 发送短信验证码
│   │   ├── POST /register           # 用户注册
│   │   ├── POST /login              # 用户登录
│   │   └── POST /refresh            # 刷新Token
│   │
│   ├── /user          # 用户业务（需要用户Token）
│   │   ├── GET  /info               # 获取用户信息
│   │   ├── POST /realname/submit    # 提交实名认证
│   │   └── POST /password/change    # 修改密码
│   │
│   ├── /device        # 设备管理（需要用户Token）
│   │   ├── GET    /list             # 获取设备列表
│   │   ├── POST   /add              # 添加设备
│   │   ├── GET    /{deviceId}       # 获取设备详情
│   │   ├── PUT    /{deviceId}       # 更新设备
│   │   └── DELETE /{deviceId}       # 删除设备
│   │
│   └── /flight        # 飞行计划（需要用户Token）
│       ├── POST /plan/create        # 创建飞行计划
│       ├── POST /plan/submit/{planId}       # 提交飞行计划
│       ├── POST /plan/cancel/{planId}       # 取消飞行计划
│       ├── GET  /plan/list          # 获取飞行计划列表
│       ├── GET  /plan/{planId}      # 获取飞行计划详情
│       ├── POST /activation/code/{planId}   # 获取激活码
│       └── POST /activation/refresh/{planId} # 刷新激活码
│
└── /admin             # 后台管理模块（需要管理员Token）
    ├── /auth
    │   └── POST /login            # 管理员登录
    ├── /user
    │   ├── GET  /list             # 用户列表
    │   └── POST /realname/audit   # 实名认证审核
    ├── /device
    │   └── GET  /list             # 设备列表
    ├── /flight
    │   ├── GET  /plan/list        # 飞行计划列表
    │   └── POST /plan/audit       # 飞行计划审核
    └── /statistics
        └── GET  /overview         # 数据统计概览
```

### 目录结构

```
uav-server/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI入口
│   ├── config.py            # 配置文件
│   ├── api/
│   │   ├── __init__.py
│   │   └── v1/
│   │       ├── __init__.py  # 路由注册
│   │       ├── app/         # 用户端接口
│   │       │   ├── __init__.py
│   │       │   ├── auth.py      # 用户认证
│   │       │   ├── user.py      # 用户业务
│   │       │   ├── device.py    # 设备管理
│   │       │   └── flight.py    # 飞行计划
│   │       └── admin/       # 后台管理接口
│   │           ├── __init__.py
│   │           ├── auth.py
│   │           ├── user.py
│   │           ├── device.py
│   │           ├── flight.py
│   │           └── statistics.py
│   ├── models/              # 数据模型
│   ├── schemas/             # Pydantic模型
│   ├── core/                # 核心工具
│   └── db/                  # 数据库
├── docs/
│   └── api_document.md      # API文档
└── requirements.txt
```

---

## 通用说明

### 请求格式

- 所有请求和响应均为 JSON 格式
- Content-Type: `application/json`
- 字符编码: UTF-8

### 响应格式

```json
{
  "code": 200,
  "message": "success",
  "data": {},
  "timestamp": 1713240000000,
  "request_id": "uuid"
}
```

### 认证方式

大部分接口需要在请求头中携带 JWT Token：

```
Authorization: Bearer <access_token>
```

### 时间格式

所有时间字段使用 ISO 8601 格式：`YYYY-MM-DDTHH:mm:ssZ`

---

## 用户端认证模块

### 1. 发送短信验证码

**接口地址**: `POST /app/auth/sms/send`

**请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| phone | string | 是 | 手机号，11位数字 |
| bizType | string | 是 | 业务类型：REGISTER/LOGIN/RESET_PASSWORD |

**请求示例**:

```json
{
  "phone": "13800138000",
  "bizType": "REGISTER"
}
```

**响应示例**:

```json
{
  "code": 200,
  "message": "验证码发送成功",
  "data": {
    "expireSeconds": 300
  }
}
```

---

### 2. 用户注册

**接口地址**: `POST /app/auth/register`

**请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| phone | string | 是 | 手机号 |
| verifyCode | string | 是 | 短信验证码 |
| password | string | 否 | 密码，6-32位 |

**请求示例**:

```json
{
  "phone": "13800138000",
  "verifyCode": "123456",
  "password": "password123"
}
```

**响应示例**:

```json
{
  "code": 200,
  "message": "注册成功",
  "data": {
    "userId": "U202404170001",
    "userNo": "U20240417PKJBM8FB",
    "accessToken": "eyJhbGciOiJIUzI1NiIs...",
    "refreshToken": "eyJhbGciOiJIUzI1NiIs...",
    "expiresIn": 7200
  }
}
```

---

### 3. 用户登录

**接口地址**: `POST /app/auth/login`

**请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| phone | string | 是 | 手机号 |
| verifyCode | string | 否 | 短信验证码（与password二选一） |
| password | string | 否 | 密码（与verifyCode二选一） |

**请求示例**:

```json
{
  "phone": "13800138000",
  "password": "password123"
}
```

**响应示例**:

```json
{
  "code": 200,
  "message": "登录成功",
  "data": {
    "userId": "U202404170001",
    "userNo": "U20240417PKJBM8FB",
    "accessToken": "eyJhbGciOiJIUzI1NiIs...",
    "refreshToken": "eyJhbGciOiJIUzI1NiIs...",
    "expiresIn": 7200
  }
}
```

---

### 4. 刷新 Token

**接口地址**: `POST /app/auth/refresh`

**请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| refreshToken | string | 是 | Refresh Token |

**请求示例**:

```json
{
  "refreshToken": "eyJhbGciOiJIUzI1NiIs..."
}
```

**响应示例**:

```json
{
  "code": 200,
  "message": "刷新成功",
  "data": {
    "accessToken": "eyJhbGciOiJIUzI1NiIs...",
    "expiresIn": 7200
  }
}
```

---

## 用户模块

### 1. 获取用户信息

**接口地址**: `GET /user/info`

**认证**: 需要 Bearer Token

**请求参数**: 无

**响应示例**:

```json
{
  "code": 200,
  "message": "success",
  "data": {
    "userId": "U202404170001",
    "userNo": "U20240417PKJBM8FB",
    "phone": "138****8000",
    "nickname": "飞手001",
    "avatar": "https://example.com/avatar.jpg",
    "userType": 1,
    "realNameStatus": 2
  }
}
```

---

### 2. 提交实名认证

**接口地址**: `POST /user/realname/submit`

**认证**: 需要 Bearer Token

**请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| realName | string | 是 | 真实姓名 |
| idCard | string | 是 | 身份证号，18位 |

**请求示例**:

```json
{
  "realName": "张三",
  "idCard": "110101199001011234"
}
```

**响应示例**:

```json
{
  "code": 200,
  "message": "实名认证提交成功",
  "data": {
    "authStatus": 1,
    "submitTime": "2024-04-17T10:00:00Z"
  }
}
```

---

### 3. 修改密码

**接口地址**: `POST /user/password/change`

**认证**: 需要 Bearer Token

**请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| oldPassword | string | 是 | 旧密码 |
| newPassword | string | 是 | 新密码，6-32位 |

**请求示例**:

```json
{
  "oldPassword": "password123",
  "newPassword": "newpassword456"
}
```

**响应示例**:

```json
{
  "code": 200,
  "message": "密码修改成功"
}
```

---

## 设备模块

### 1. 获取设备列表

**接口地址**: `GET /device/list`

**认证**: 需要 Bearer Token

**请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| page | int | 否 | 页码，默认1 |
| size | int | 否 | 每页数量，默认10，最大100 |
| status | int | 否 | 状态筛选：0-禁用, 1-正常, 2-报废 |

**响应示例**:

```json
{
  "code": 200,
  "message": "success",
  "data": {
    "total": 5,
    "page": 1,
    "size": 10,
    "pages": 1,
    "list": [
      {
        "deviceId": "D202404170001",
        "deviceNo": "D20240417ABC123",
        "snCode": "SN123456789",
        "productModel": "Mavic 3",
        "productName": "DJI Mavic 3",
        "uavType": 2,
        "uavTypeName": "轻型",
        "registrationNo": "UAS123456789",
        "registrationStatus": 1,
        "status": 1,
        "createTime": "2024-04-17T10:00:00Z"
      }
    ]
  }
}
```

---

### 2. 添加设备

**接口地址**: `POST /device/add`

**认证**: 需要 Bearer Token

**请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| snCode | string | 是 | 设备SN码，唯一 |
| productModel | string | 是 | 产品型号 |
| productName | string | 否 | 产品名称 |
| manufacturer | string | 否 | 制造商 |
| weight | float | 否 | 重量(kg) |
| uavType | int | 是 | 无人机类型：1-微型, 2-轻型, 3-小型, 4-中型, 5-大型 |
| uavCategory | int | 是 | 类别：1-多旋翼, 2-固定翼, 3-直升机, 4-其他 |
| maxFlightHeight | int | 否 | 最大飞行高度(m)，默认120 |
| maxFlightSpeed | float | 否 | 最大飞行速度(m/s) |
| registrationNo | string | 否 | 实名登记号 |

**请求示例**:

```json
{
  "snCode": "SN123456789",
  "productModel": "Mavic 3",
  "productName": "DJI Mavic 3",
  "manufacturer": "DJI",
  "weight": 0.895,
  "uavType": 2,
  "uavCategory": 1,
  "maxFlightHeight": 120,
  "maxFlightSpeed": 20.0,
  "registrationNo": "UAS123456789"
}
```

**响应示例**:

```json
{
  "code": 200,
  "message": "设备添加成功",
  "data": {
    "deviceId": "D202404170001",
    "deviceNo": "D20240417ABC123",
    "snCode": "SN123456789",
    "productModel": "Mavic 3",
    "uavType": 2,
    "uavCategory": 1,
    "maxFlightHeight": 120,
    "status": 1,
    "createTime": "2024-04-17T10:00:00Z"
  }
}
```

---

### 3. 获取设备详情

**接口地址**: `GET /device/{deviceId}`

**认证**: 需要 Bearer Token

**路径参数**:

| 参数名 | 类型 | 说明 |
|--------|------|------|
| deviceId | string | 设备ID |

**响应示例**:

```json
{
  "code": 200,
  "message": "success",
  "data": {
    "deviceId": "D202404170001",
    "deviceNo": "D20240417ABC123",
    "snCode": "SN123456789",
    "productModel": "Mavic 3",
    "productName": "DJI Mavic 3",
    "manufacturer": "DJI",
    "weight": 0.895,
    "uavType": 2,
    "uavCategory": 1,
    "maxFlightHeight": 120,
    "maxFlightSpeed": 20.0,
    "registrationNo": "UAS123456789",
    "registrationStatus": 1,
    "status": 1,
    "remark": null,
    "createTime": "2024-04-17T10:00:00Z",
    "updateTime": "2024-04-17T10:00:00Z"
  }
}
```

---

### 4. 更新设备

**接口地址**: `PUT /device/{deviceId}`

**认证**: 需要 Bearer Token

**路径参数**:

| 参数名 | 类型 | 说明 |
|--------|------|------|
| deviceId | string | 设备ID |

**请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| productModel | string | 否 | 产品型号 |
| productName | string | 否 | 产品名称 |
| manufacturer | string | 否 | 制造商 |
| weight | float | 否 | 重量(kg) |
| uavType | int | 否 | 无人机类型：1-5 |
| uavCategory | int | 否 | 类别：1-多旋翼, 2-固定翼, 3-直升机, 4-其他 |
| maxFlightHeight | int | 否 | 最大飞行高度(m) |
| maxFlightSpeed | float | 否 | 最大飞行速度(m/s) |
| registrationNo | string | 否 | 实名登记号 |
| registrationStatus | int | 否 | 登记状态：0-未登记, 1-已登记 |
| status | int | 否 | 状态：0-禁用, 1-正常, 2-报废 |
| remark | string | 否 | 备注 |

**请求示例**:

```json
{
  "productName": "DJI Mavic 3 Pro",
  "maxFlightHeight": 150,
  "remark": "更新设备信息"
}
```

**响应示例**:

```json
{
  "code": 200,
  "message": "设备更新成功",
  "data": {
    "deviceId": "D202404170001",
    "deviceNo": "D20240417ABC123",
    "productName": "DJI Mavic 3 Pro",
    "maxFlightHeight": 150,
    "remark": "更新设备信息",
    "updateTime": "2024-04-17T12:00:00Z"
  }
}
```

---

### 5. 删除设备

**接口地址**: `DELETE /device/{deviceId}`

**认证**: 需要 Bearer Token

**路径参数**:

| 参数名 | 类型 | 说明 |
|--------|------|------|
| deviceId | string | 设备ID |

**响应示例**:

```json
{
  "code": 200,
  "message": "设备删除成功",
  "data": {
    "deviceId": "D202404170001"
  }
}
```

**说明**: 此接口为软删除，设备数据仍保留在数据库中，仅标记为已删除。

---

## 飞行计划模块

### 1. 创建飞行计划

**接口地址**: `POST /flight/plan/create`

**认证**: 需要 Bearer Token

**请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| deviceId | string | 是 | 无人机ID |
| flightPurpose | string | 是 | 飞行目的 |
| flightType | int | 是 | 飞行类型：1-测试, 2-作业, 3-培训, 4-娱乐, 5-其他 |
| startTime | string | 是 | 开始时间，ISO 8601格式 |
| endTime | string | 是 | 结束时间，ISO 8601格式 |
| maxHeight | int | 是 | 最大飞行高度(m) |
| flightSpeed | float | 否 | 飞行速度(m/s) |
| flightArea | object | 是 | 飞行区域，GeoJSON Polygon格式 |
| center | object | 是 | 中心点，GeoJSON Point格式 |
| address | string | 否 | 地址描述 |

**请求示例**:

```json
{
  "deviceId": "D202404170001",
  "flightPurpose": "航拍测试",
  "flightType": 1,
  "startTime": "2024-04-20T08:00:00Z",
  "endTime": "2024-04-20T10:00:00Z",
  "maxHeight": 120,
  "flightSpeed": 10.0,
  "flightArea": {
    "type": "Polygon",
    "coordinates": [
      [
        [116.397428, 39.90923],
        [116.397428, 39.91923],
        [116.407428, 39.91923],
        [116.407428, 39.90923],
        [116.397428, 39.90923]
      ]
    ]
  },
  "center": {
    "type": "Point",
    "coordinates": [116.402428, 39.91423]
  },
  "address": "北京市朝阳区xxx"
}
```

**响应示例**:

```json
{
  "code": 200,
  "message": "创建成功",
  "data": {
    "planId": "FP202404170001",
    "planNo": "FP20240417XYZ789",
    "planStatus": 0,
    "conflictCheck": {
      "hasConflict": false,
      "conflictPlans": []
    }
  }
}
```

---

### 2. 提交飞行计划

**接口地址**: `POST /flight/plan/submit/{planId}`

**认证**: 需要 Bearer Token

**路径参数**:

| 参数名 | 类型 | 说明 |
|--------|------|------|
| planId | string | 计划ID |

**响应示例**:

```json
{
  "code": 200,
  "message": "提交成功",
  "data": {
    "planId": "FP202404170001",
    "planStatus": 1,
    "submitTime": "2024-04-17T14:00:00Z"
  }
}
```

---

### 3. 取消飞行计划

**接口地址**: `POST /flight/plan/cancel/{planId}`

**认证**: 需要 Bearer Token

**路径参数**:

| 参数名 | 类型 | 说明 |
|--------|------|------|
| planId | string | 计划ID |

**请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| cancelReason | string | 否 | 取消原因 |

**请求示例**:

```json
{
  "cancelReason": "天气原因，取消飞行"
}
```

**响应示例**:

```json
{
  "code": 200,
  "message": "取消成功",
  "data": {
    "planId": "FP202404170001",
    "planStatus": 4,
    "cancelTime": "2024-04-18T10:00:00Z"
  }
}
```

---

### 4. 获取飞行计划列表

**接口地址**: `GET /flight/plan/list`

**认证**: 需要 Bearer Token

**查询参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| page | int | 否 | 页码，默认1 |
| size | int | 否 | 每页数量，默认10，最大100 |
| status | int | 否 | 状态筛选：0-草稿, 1-待审核, 2-审核通过, 3-审核拒绝, 4-已取消 |
| startDate | string | 否 | 开始日期筛选，ISO 8601格式 |
| endDate | string | 否 | 结束日期筛选，ISO 8601格式 |

**响应示例**:

```json
{
  "code": 200,
  "message": "success",
  "data": {
    "total": 10,
    "page": 1,
    "size": 10,
    "pages": 1,
    "list": [
      {
        "planId": "FP202404170001",
        "planNo": "FP20240417XYZ789",
        "deviceId": "D202404170001",
        "deviceModel": "Mavic 3",
        "planStatus": 2,
        "planStatusName": "审核通过",
        "flightPurpose": "航拍测试",
        "startTime": "2024-04-20T08:00:00Z",
        "endTime": "2024-04-20T10:00:00Z",
        "maxHeight": 120,
        "canActivate": true,
        "createTime": "2024-04-17T10:00:00Z"
      }
    ]
  }
}
```

---

### 5. 获取飞行计划详情

**接口地址**: `GET /flight/plan/{planId}`

**认证**: 需要 Bearer Token

**路径参数**:

| 参数名 | 类型 | 说明 |
|--------|------|------|
| planId | string | 计划ID |

**响应示例**:

```json
{
  "code": 200,
  "message": "success",
  "data": {
    "planId": "FP202404170001",
    "planNo": "FP20240417XYZ789",
    "userId": "U202404170001",
    "deviceId": "D202404170001",
    "planStatus": 2,
    "flightPurpose": "航拍测试",
    "flightType": 1,
    "startTime": "2024-04-20T08:00:00Z",
    "endTime": "2024-04-20T10:00:00Z",
    "maxHeight": 120,
    "flightSpeed": 10.0,
    "pilotCount": 1,
    "isVlos": true,
    "flightArea": {
      "type": "Polygon",
      "coordinates": [
        [
          [116.397428, 39.90923],
          [116.397428, 39.91923],
          [116.407428, 39.91923],
          [116.407428, 39.90923],
          [116.397428, 39.90923]
        ]
      ]
    },
    "center": {
      "type": "Point",
      "coordinates": [116.402428, 39.91423]
    },
    "address": "北京市朝阳区xxx",
    "submitTime": "2024-04-17T14:00:00Z",
    "auditTime": "2024-04-17T16:00:00Z",
    "auditRemark": "符合飞行条件，同意申请",
    "auditLogs": [
      {
        "fromStatus": 0,
        "toStatus": 1,
        "operatorType": 1,
        "operatorName": "13800138000",
        "remark": "提交审核",
        "createTime": "2024-04-17T14:00:00Z"
      },
      {
        "fromStatus": 1,
        "toStatus": 2,
        "operatorType": 3,
        "operatorName": "admin",
        "remark": "审核通过",
        "createTime": "2024-04-17T16:00:00Z"
      }
    ],
    "createTime": "2024-04-17T10:00:00Z",
    "updateTime": "2024-04-17T16:00:00Z"
  }
}
```

---

## 激活码模块

### 1. 获取激活码

**接口地址**: `POST /flight/activation/code/{planId}`

**认证**: 需要 Bearer Token

**路径参数**:

| 参数名 | 类型 | 说明 |
|--------|------|------|
| planId | string | 计划ID |

**响应示例**:

```json
{
  "code": 200,
  "message": "success",
  "data": {
    "activationCode": "123456",
    "planId": "FP202404170001",
    "validStartTime": "2024-04-20T08:00:00Z",
    "validEndTime": "2024-04-20T10:00:00Z",
    "remainingSeconds": 7200,
    "refreshCount": 0,
    "maxRefreshCount": 3
  }
}
```

---

### 2. 刷新激活码

**接口地址**: `POST /flight/activation/refresh/{planId}`

**认证**: 需要 Bearer Token

**路径参数**:

| 参数名 | 类型 | 说明 |
|--------|------|------|
| planId | string | 计划ID |

**响应示例**:

```json
{
  "code": 200,
  "message": "刷新成功",
  "data": {
    "activationCode": "654321",
    "validStartTime": "2024-04-20T08:00:00Z",
    "validEndTime": "2024-04-20T10:00:00Z",
    "remainingSeconds": 7200,
    "refreshCount": 1,
    "maxRefreshCount": 3
  }
}
```

---

## 后台管理模块

### 1. 管理员登录

**接口地址**: `POST /admin/auth/login`

**请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| username | string | 是 | 用户名 |
| password | string | 是 | 密码 |
| captcha | string | 是 | 验证码 |

**响应示例**:

```json
{
  "code": 200,
  "message": "登录成功",
  "data": {
    "adminId": 1,
    "username": "admin",
    "accessToken": "eyJhbGciOiJIUzI1NiIs...",
    "expiresIn": 7200
  }
}
```

---

### 2. 用户列表查询

**接口地址**: `GET /admin/user/list`

**认证**: 需要管理员 Token

**查询参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| page | int | 否 | 页码，默认1 |
| size | int | 否 | 每页数量，默认20 |
| phone | string | 否 | 手机号筛选 |
| realNameStatus | int | 否 | 实名状态筛选 |
| startDate | string | 否 | 注册开始日期 |
| endDate | string | 否 | 注册结束日期 |

**响应示例**:

```json
{
  "code": 200,
  "message": "success",
  "data": {
    "total": 100,
    "page": 1,
    "size": 20,
    "pages": 5,
    "list": [
      {
        "userId": "U202404170001",
        "userNo": "U20240417PKJBM8FB",
        "phone": "138****8000",
        "nickname": "飞手001",
        "userType": 1,
        "realNameStatus": 2,
        "status": 1,
        "createTime": "2024-04-17T10:00:00Z"
      }
    ]
  }
}
```

---

### 3. 实名认证审核

**接口地址**: `POST /admin/user/realname/audit`

**认证**: 需要管理员 Token

**请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| userId | string | 是 | 用户ID |
| auditResult | int | 是 | 审核结果：2-通过, 3-拒绝 |
| rejectReason | string | 否 | 拒绝原因 |

**请求示例**:

```json
{
  "userId": "U202404170001",
  "auditResult": 2
}
```

**响应示例**:

```json
{
  "code": 200,
  "message": "审核成功"
}
```

---

### 4. 飞行计划审核

**接口地址**: `POST /admin/flight/plan/audit`

**认证**: 需要管理员 Token

**请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| planId | string | 是 | 计划ID |
| auditResult | int | 是 | 审核结果：2-通过, 3-拒绝 |
| auditRemark | string | 否 | 审核备注 |

**请求示例**:

```json
{
  "planId": "FP202404170001",
  "auditResult": 2,
  "auditRemark": "符合飞行条件，同意申请"
}
```

**响应示例**:

```json
{
  "code": 200,
  "message": "审核成功"
}
```

---

### 5. 数据统计概览

**接口地址**: `GET /admin/statistics/overview`

**认证**: 需要管理员 Token

**响应示例**:

```json
{
  "code": 200,
  "message": "success",
  "data": {
    "userStats": {
      "total": 1000,
      "todayNew": 10,
      "realNameVerified": 800
    },
    "deviceStats": {
      "total": 500,
      "todayNew": 5
    },
    "planStats": {
      "total": 2000,
      "todayNew": 20,
      "pending": 15,
      "approved": 1500,
      "rejected": 100,
      "cancelled": 385
    },
    "flightStats": {
      "todayFlights": 50,
      "todayDuration": 36000
    }
  }
}
```

---

## 错误码说明

### HTTP 状态码

| 状态码 | 说明 |
|--------|------|
| 200 | 请求成功 |
| 400 | 请求参数错误 |
| 401 | 未授权，Token无效或过期 |
| 403 | 禁止访问，权限不足 |
| 404 | 资源不存在 |
| 429 | 请求过于频繁 |
| 500 | 服务器内部错误 |

### 业务错误码

| 错误码 | 说明 | 处理建议 |
|--------|------|----------|
| 1001 | 验证码错误或已过期 | 重新获取验证码 |
| 1002 | 手机号已注册 | 直接登录 |
| 1003 | 手机号未注册 | 先注册 |
| 1004 | 密码错误 | 检查密码或重置 |
| 1005 | 未实名认证 | 先完成实名认证 |
| 1006 | 实名认证审核中 | 等待审核完成 |
| 1007 | 设备SN已存在 | 检查SN码 |
| 1008 | 飞行计划时间冲突 | 调整飞行时间 |
| 1009 | 飞行区域在禁飞区内 | 调整飞行区域 |
| 1010 | 激活码无效或已过期 | 重新获取激活码 |
| 1011 | 飞行计划状态不允许此操作 | 检查计划状态 |
| 1012 | UOM系统对接失败 | 稍后重试或联系管理员 |

---

## 附录

### 枚举值定义

#### 用户类型 (user_type)
- `1`: 个人用户
- `2`: 企业用户

#### 无人机类型 (uav_type)
- `1`: 微型 (<250g)
- `2`: 轻型 (250g-4kg)
- `3`: 小型 (4kg-15kg)
- `4`: 中型 (15kg-116kg)
- `5`: 大型 (>116kg)

#### 飞行计划状态 (plan_status)
- `0`: 草稿
- `1`: 待审核
- `2`: 审核通过
- `3`: 审核拒绝
- `4`: 已取消
- `5`: 已过期
- `6`: 飞行中
- `7`: 已完成

#### 激活码状态 (activation_status)
- `0`: 未使用
- `1`: 已使用
- `2`: 已过期
- `3`: 已作废

---

*文档结束*
