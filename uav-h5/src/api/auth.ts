import request from '@/utils/request'
import type { ApiResponse, LoginResponse, SmsCodeResponse } from '@/types'

// 发送短信验证码
export const sendSmsCode = (data: { phone: string; bizType: string }) => {
  return request.post<SmsCodeResponse>('/app/auth/sms/send', data)
}

// 用户注册
export const register = (data: {
  phone: string
  verifyCode: string
  password?: string
}) => {
  return request.post<LoginResponse>('/app/auth/register', data)
}

// 用户登录
export const login = (data: {
  phone: string
  verifyCode?: string
  password?: string
}) => {
  return request.post<LoginResponse>('/app/auth/login', data)
}

// 刷新Token
export const refreshToken = (data: { refreshToken: string }) => {
  return request.post<{ accessToken: string; expiresIn: number }>('/app/auth/refresh', data)
}
