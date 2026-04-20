import request from '@/utils/request'
import type { AdminLoginRequest, AdminLoginResponse, StatisticsOverview, PageResult, UserInfo, FlightPlan, Device, RealNameInfo } from '@/types'

// 管理员登录
export const adminLogin = (data: AdminLoginRequest) => {
  return request.post<AdminLoginResponse>('/admin/auth/login', data)
}

// 获取统计数据
export const getStatistics = () => {
  return request.get<StatisticsOverview>('/admin/statistics/overview')
}

// 用户管理
export const getUserList = (params: {
  page?: number
  size?: number
  phone?: string
  realNameStatus?: number
  startDate?: string
  endDate?: string
}) => {
  return request.get<PageResult<UserInfo>>('/admin/user/list', { params })
}

// 实名认证审核
export const auditRealName = (data: {
  userId: string
  auditResult: number
  rejectReason?: string
}) => {
  return request.post('/admin/user/realname/audit', data)
}

// 设备管理
export const getDeviceList = (params: {
  page?: number
  size?: number
  snCode?: string
  status?: number
}) => {
  return request.get<PageResult<Device>>('/admin/device/list', { params })
}

// 飞行计划管理
export const getPlanList = (params: {
  page?: number
  size?: number
  status?: number
  startDate?: string
  endDate?: string
}) => {
  return request.get<PageResult<FlightPlan>>('/admin/flight/plan/list', { params })
}

// 飞行计划审核
export const auditPlan = (data: {
  planId: string
  auditResult: number
  auditRemark?: string
}) => {
  return request.post('/admin/flight/plan/audit', data)
}
