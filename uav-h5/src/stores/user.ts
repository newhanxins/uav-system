import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { tokenStorage, userStorage } from '@/utils/storage'
import { getUserInfo } from '@/api/user'
import type { UserInfo } from '@/types'

export const useUserStore = defineStore('user', () => {
  // State
  const token = ref<string | null>(tokenStorage.getToken())
  const refreshToken = ref<string | null>(tokenStorage.getRefreshToken())
  const userInfo = ref<UserInfo | null>(userStorage.getUserInfo<UserInfo>())

  // Getters
  const isLoggedIn = computed(() => !!token.value)
  const hasRealName = computed(() => userInfo.value?.realNameStatus === 2)

  // Actions
  const setToken = (accessToken: string, refresh: string) => {
    token.value = accessToken
    refreshToken.value = refresh
    tokenStorage.setToken(accessToken)
    tokenStorage.setRefreshToken(refresh)
  }

  const setUserInfo = (info: UserInfo) => {
    userInfo.value = info
    userStorage.setUserInfo(info)
  }

  const fetchUserInfo = async () => {
    try {
      const data = await getUserInfo()
      setUserInfo(data)
      return data
    } catch (error) {
      return null
    }
  }

  const logout = () => {
    token.value = null
    refreshToken.value = null
    userInfo.value = null
    tokenStorage.removeToken()
    tokenStorage.removeRefreshToken()
    userStorage.removeUserInfo()
  }

  const updateToken = (accessToken: string) => {
    token.value = accessToken
    tokenStorage.setToken(accessToken)
  }

  return {
    token,
    refreshToken,
    userInfo,
    isLoggedIn,
    hasRealName,
    setToken,
    setUserInfo,
    fetchUserInfo,
    logout,
    updateToken,
  }
})
