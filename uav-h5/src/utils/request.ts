import axios, { type AxiosInstance, type AxiosRequestConfig, type AxiosResponse } from 'axios'
import { showToast, showLoadingToast, closeToast } from 'vant'
import { useUserStore } from '@/stores/user'
import router from '@/router'

// 创建 axios 实例
const request: AxiosInstance = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || '/api',
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
})

// 请求队列（用于取消重复请求）
const pendingMap = new Map<string, AbortController>()

// 生成请求key
const getRequestKey = (config: AxiosRequestConfig): string => {
  return `${config.method}_${config.url}_${JSON.stringify(config.params)}_${JSON.stringify(config.data)}`
}

// 添加请求到队列
const addPending = (config: AxiosRequestConfig): void => {
  const key = getRequestKey(config)
  const controller = new AbortController()
  config.signal = controller.signal
  pendingMap.set(key, controller)
}

// 移除请求
const removePending = (config: AxiosRequestConfig): void => {
  const key = getRequestKey(config)
  if (pendingMap.has(key)) {
    pendingMap.get(key)?.abort()
    pendingMap.delete(key)
  }
}

// 请求拦截器
request.interceptors.request.use(
  (config) => {
    // 移除重复请求
    removePending(config)
    addPending(config)

    // 添加token
    const userStore = useUserStore()
    if (userStore.token) {
      config.headers.Authorization = `Bearer ${userStore.token}`
    }

    // 显示加载提示
    if (config.showLoading) {
      showLoadingToast({
        message: '加载中...',
        forbidClick: true,
        duration: 0,
      })
    }

    return config
  },
  (error) => {
    closeToast()
    return Promise.reject(error)
  }
)

// 响应拦截器
request.interceptors.response.use(
  (response: AxiosResponse) => {
    removePending(response.config)
    closeToast()

    const { code, message, data } = response.data

    // 业务成功
    if (code === 200) {
      return data
    }

    // Token过期
    if (code === 401) {
      const userStore = useUserStore()
      userStore.logout()
      router.push('/login')
      showToast('登录已过期，请重新登录')
      return Promise.reject(new Error('登录已过期'))
    }

    // 其他业务错误
    showToast(message || '请求失败')
    return Promise.reject(new Error(message))
  },
  (error) => {
    closeToast()

    if (error.name === 'AbortError') {
      return Promise.reject(new Error('请求已取消'))
    }

    const { response } = error

    if (response) {
      switch (response.status) {
        case 400:
          showToast('请求参数错误')
          break
        case 401:
          showToast('未授权，请重新登录')
          router.push('/login')
          break
        case 403:
          showToast('拒绝访问')
          break
        case 404:
          showToast('请求的资源不存在')
          break
        case 429:
          showToast('请求过于频繁，请稍后再试')
          break
        case 500:
          showToast('服务器内部错误')
          break
        default:
          showToast(`请求失败: ${response.status}`)
      }
    } else {
      showToast('网络连接失败，请检查网络')
    }

    return Promise.reject(error)
  }
)

// 扩展 AxiosRequestConfig 类型
declare module 'axios' {
  interface AxiosRequestConfig {
    showLoading?: boolean
  }
}

export default request
