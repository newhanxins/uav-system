// 本地存储工具类

const TOKEN_KEY = 'uav_token'
const REFRESH_TOKEN_KEY = 'uav_refresh_token'
const USER_INFO_KEY = 'uav_user_info'

// Token 管理
export const tokenStorage = {
  getToken(): string | null {
    return localStorage.getItem(TOKEN_KEY)
  },

  setToken(token: string): void {
    localStorage.setItem(TOKEN_KEY, token)
  },

  removeToken(): void {
    localStorage.removeItem(TOKEN_KEY)
  },

  getRefreshToken(): string | null {
    return localStorage.getItem(REFRESH_TOKEN_KEY)
  },

  setRefreshToken(token: string): void {
    localStorage.setItem(REFRESH_TOKEN_KEY, token)
  },

  removeRefreshToken(): void {
    localStorage.removeItem(REFRESH_TOKEN_KEY)
  },
}

// 用户信息管理
export const userStorage = {
  getUserInfo<T>(): T | null {
    const data = localStorage.getItem(USER_INFO_KEY)
    return data ? JSON.parse(data) : null
  },

  setUserInfo(userInfo: unknown): void {
    localStorage.setItem(USER_INFO_KEY, JSON.stringify(userInfo))
  },

  removeUserInfo(): void {
    localStorage.removeItem(USER_INFO_KEY)
  },
}

// 通用存储
export const storage = {
  get<T>(key: string): T | null {
    const data = localStorage.getItem(key)
    if (!data) return null
    try {
      return JSON.parse(data)
    } catch {
      return data as T
    }
  },

  set(key: string, value: unknown): void {
    if (typeof value === 'string') {
      localStorage.setItem(key, value)
    } else {
      localStorage.setItem(key, JSON.stringify(value))
    }
  },

  remove(key: string): void {
    localStorage.removeItem(key)
  },

  clear(): void {
    localStorage.clear()
  },
}

// Session 存储
export const sessionStorage = {
  get<T>(key: string): T | null {
    const data = window.sessionStorage.getItem(key)
    if (!data) return null
    try {
      return JSON.parse(data)
    } catch {
      return data as T
    }
  },

  set(key: string, value: unknown): void {
    if (typeof value === 'string') {
      window.sessionStorage.setItem(key, value)
    } else {
      window.sessionStorage.setItem(key, JSON.stringify(value))
    }
  },

  remove(key: string): void {
    window.sessionStorage.removeItem(key)
  },

  clear(): void {
    window.sessionStorage.clear()
  },
}
