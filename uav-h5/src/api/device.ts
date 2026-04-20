import request from '@/utils/request'
import type { Device, PageResult } from '@/types'

// 获取设备列表
export const getDeviceList = (params?: {
  page?: number
  size?: number
  status?: number
}) => {
  return request.get<PageResult<Device>>('/app/device/list', { params })
}

// 添加设备
export const addDevice = (data: {
  snCode: string
  productModel: string
  productName?: string
  manufacturer?: string
  weight?: number
  uavType: number
  uavCategory: number
  maxFlightHeight?: number
  registrationNo?: string
}) => {
  return request.post<Device>('/app/device/add', data)
}

// 获取设备详情
export const getDeviceDetail = (deviceId: string) => {
  return request.get<Device>(`/app/device/${deviceId}`)
}

// 更新设备
export const updateDevice = (deviceId: string, data: Partial<Device>) => {
  return request.put<Device>(`/app/device/${deviceId}`, data)
}

// 删除设备
export const deleteDevice = (deviceId: string) => {
  return request.delete(`/app/device/${deviceId}`)
}
