import request from '@/utils/request'
import type { FlightPlan, ActivationCode, PageResult, GeoJSONPolygon, GeoJSONPoint } from '@/types'

// 创建飞行计划
export const createFlightPlan = (data: {
  deviceId: string
  flightPurpose: string
  flightType: number
  startTime: string
  endTime: string
  maxHeight: number
  flightSpeed?: number
  flightArea: GeoJSONPolygon
  center: GeoJSONPoint
  address?: string
}) => {
  return request.post<{
    planId: string
    planNo: string
    planStatus: number
    conflictCheck: {
      hasConflict: boolean
      conflictPlans: string[]
    }
  }>('/app/flight/plan/create', data)
}

// 提交飞行计划
export const submitFlightPlan = (planId: string) => {
  return request.post<{
    planId: string
    planStatus: number
    submitTime: string
  }>(`/app/flight/plan/submit/${planId}`)
}

// 取消飞行计划
export const cancelFlightPlan = (planId: string, data?: { cancelReason?: string }) => {
  return request.post<{
    planId: string
    planStatus: number
    cancelTime: string
  }>(`/app/flight/plan/cancel/${planId}`, data)
}

// 获取飞行计划列表
export const getFlightPlanList = (params?: {
  page?: number
  size?: number
  status?: number
  startDate?: string
  endDate?: string
}) => {
  return request.get<PageResult<FlightPlan>>('/app/flight/plan/list', { params })
}

// 获取飞行计划详情
export const getFlightPlanDetail = (planId: string) => {
  return request.get<FlightPlan>(`/app/flight/plan/${planId}`)
}

// 获取激活码
export const getActivationCode = (planId: string) => {
  return request.post<ActivationCode>(`/app/flight/activation/code/${planId}`)
}

// 刷新激活码
export const refreshActivationCode = (planId: string) => {
  return request.post<ActivationCode>(`/app/flight/activation/refresh/${planId}`)
}
