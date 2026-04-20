const TOKEN_KEY = 'uav_admin_token'
const ADMIN_INFO_KEY = 'uav_admin_info'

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
}

export const adminStorage = {
  getAdminInfo<T>(): T | null {
    const data = localStorage.getItem(ADMIN_INFO_KEY)
    return data ? JSON.parse(data) : null
  },

  setAdminInfo(adminInfo: unknown): void {
    localStorage.setItem(ADMIN_INFO_KEY, JSON.stringify(adminInfo))
  },

  removeAdminInfo(): void {
    localStorage.removeItem(ADMIN_INFO_KEY)
  },
}
