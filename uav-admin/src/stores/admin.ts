import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { tokenStorage, adminStorage } from '@/utils/storage'
import type { AdminLoginResponse } from '@/types'

interface AdminInfo {
  adminId: number
  username: string
}

export const useAdminStore = defineStore('admin', () => {
  // State
  const token = ref<string | null>(tokenStorage.getToken())
  const adminInfo = ref<AdminInfo | null>(adminStorage.getAdminInfo<AdminInfo>())

  // Getters
  const isLoggedIn = computed(() => !!token.value)

  // Actions
  const setToken = (accessToken: string) => {
    token.value = accessToken
    tokenStorage.setToken(accessToken)
  }

  const setAdminInfo = (info: AdminInfo) => {
    adminInfo.value = info
    adminStorage.setAdminInfo(info)
  }

  const login = (data: AdminLoginResponse) => {
    setToken(data.accessToken)
    setAdminInfo({
      adminId: data.adminId,
      username: data.username,
    })
  }

  const logout = () => {
    token.value = null
    adminInfo.value = null
    tokenStorage.removeToken()
    adminStorage.removeAdminInfo()
  }

  return {
    token,
    adminInfo,
    isLoggedIn,
    setToken,
    setAdminInfo,
    login,
    logout,
  }
})
