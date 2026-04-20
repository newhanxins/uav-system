import request from '@/utils/request'
import type { UserInfo, RealNameInfo, PageResult } from '@/types'

// 获取用户信息
export const getUserInfo = () => {
  return request.get<UserInfo>('/app/user/info')
}

// 提交实名认证
export const submitRealName = (data: { realName: string; idCard: string }) => {
  return request.post<RealNameInfo>('/app/user/realname/submit', data)
}

// 修改密码
export const changePassword = (data: { oldPassword: string; newPassword: string }) => {
  return request.post('/app/user/password/change', data)
}
