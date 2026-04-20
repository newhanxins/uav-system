// 通用响应类型
export interface ApiResponse<T = unknown> {
  code: number
  message: string
  data: T
  timestamp: number
  requestId: string
}

// 分页响应类型
export interface PageResult<T> {
  total: number
  page: number
  size: number
  pages: number
  list: T[]
}

// 分页查询参数
export interface PageQuery {
  page?: number
  size?: number
}

// 管理员登录
export interface AdminLoginRequest {
  username: string
  password: string
  captcha: string
}

export interface AdminLoginResponse {
  adminId: number
  username: string
  accessToken: string
  expiresIn: number
}

// 用户信息
export interface UserInfo {
  userId: string
  userNo: string
  phone: string
  nickname: string
  avatar: string
  userType: number
  realNameStatus: number
  status: number
  createTime: string
}

// 实名认证信息
export interface RealNameInfo {
  userId: string
  realName: string
  idCard: string
  authStatus: number
  submitTime: string
}

// 设备信息
export interface Device {
  deviceId: string
  deviceNo: string
  snCode: string
  productModel: string
  productName: string
  manufacturer: string
  weight: number
  uavType: number
  uavTypeName: string
  uavCategory: number
  maxFlightHeight: number
  registrationNo: string
  registrationStatus: number
  status: number
  createTime: string
  userId: string
  userPhone: string
}

// 飞行计划
export interface FlightPlan {
  planId: string
  planNo: string
  userId: string
  userPhone: string
  deviceId: string
  deviceModel: string
  planStatus: number
  planStatusName: string
  flightPurpose: string
  flightType: number
  startTime: string
  endTime: string
  maxHeight: number
  flightSpeed: number
  address: string
  createTime: string
  auditRemark?: string
}

// 统计数据
export interface StatisticsOverview {
  userStats: {
    total: number
    todayNew: number
    realNameVerified: number
  }
  deviceStats: {
    total: number
    todayNew: number
  }
  planStats: {
    total: number
    todayNew: number
    pending: number
    approved: number
    rejected: number
    cancelled: number
  }
  flightStats: {
    todayFlights: number
    todayDuration: number
  }
}

// 枚举值
export enum RealNameStatus {
  NOT_VERIFIED = 0,
  PENDING = 1,
  VERIFIED = 2,
  REJECTED = 3,
}

export enum PlanStatus {
  DRAFT = 0,
  PENDING = 1,
  APPROVED = 2,
  REJECTED = 3,
  CANCELLED = 4,
  EXPIRED = 5,
  FLYING = 6,
  COMPLETED = 7,
}

export enum UserType {
  PERSONAL = 1,
  ENTERPRISE = 2,
}

// 菜单类型
export interface MenuItem {
  path: string
  name: string
  component?: string
  meta: {
    title: string
    icon?: string
    hidden?: boolean
    keepAlive?: boolean
  }
  children?: MenuItem[]
}
