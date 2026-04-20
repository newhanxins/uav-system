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

// 用户信息
export interface UserInfo {
  userId: string
  userNo: string
  phone: string
  nickname: string
  avatar: string
  userType: number
  realNameStatus: number
}

// 实名认证信息
export interface RealNameInfo {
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
}

// 飞行计划
export interface FlightPlan {
  planId: string
  planNo: string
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
  flightArea: GeoJSONPolygon
  center: GeoJSONPoint
  address: string
  canActivate: boolean
  createTime: string
}

// 激活码信息
export interface ActivationCode {
  activationCode: string
  planId: string
  validStartTime: string
  validEndTime: string
  remainingSeconds: number
  refreshCount: number
  maxRefreshCount: number
}

// GeoJSON 类型
export interface GeoJSONPoint {
  type: 'Point'
  coordinates: [number, number]
}

export interface GeoJSONPolygon {
  type: 'Polygon'
  coordinates: number[][][]
}

// 登录响应
export interface LoginResponse {
  userId: string
  userNo: string
  accessToken: string
  refreshToken: string
  expiresIn: number
}

// 短信验证码响应
export interface SmsCodeResponse {
  expireSeconds: number
}

// 枚举值
export enum UserType {
  PERSONAL = 1,
  ENTERPRISE = 2,
}

export enum RealNameStatus {
  NOT_VERIFIED = 0,
  PENDING = 1,
  VERIFIED = 2,
  REJECTED = 3,
}

export enum UavType {
  MICRO = 1,      // 微型 <250g
  LIGHT = 2,      // 轻型 250g-4kg
  SMALL = 3,      // 小型 4kg-15kg
  MEDIUM = 4,     // 中型 15kg-116kg
  LARGE = 5,      // 大型 >116kg
}

export enum UavCategory {
  MULTIROTOR = 1,  // 多旋翼
  FIXED_WING = 2,  // 固定翼
  HELICOPTER = 3,  // 直升机
  OTHER = 4,       // 其他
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

export enum FlightType {
  TEST = 1,
  OPERATION = 2,
  TRAINING = 3,
  ENTERTAINMENT = 4,
  OTHER = 5,
}
