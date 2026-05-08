import axios from 'axios'
import { ElMessage } from 'element-plus'
import router from '@/router'
import { useUserStore } from '@/stores/user'

const request = axios.create({
  baseURL: '/api',
  timeout: 10000
})

request.interceptors.request.use(
  (config) => {
    const userStore = useUserStore()
    if (userStore.token) {
      config.headers.Authorization = `Bearer ${userStore.token}`
    }
    return config
  },
  (error) => Promise.reject(error)
)

request.interceptors.response.use(
  (response) => {
    const { data } = response
    if (data && typeof data === 'object' && 'code' in data && data.code !== 200) {
      ElMessage.error(data.msg || '请求失败')
      return Promise.reject(data)
    }
    return data
  },
  (error) => {
    const status = error?.response?.status
    const msg = error?.response?.data?.msg

    if (status === 401) {
      ElMessage.error(msg || '登录已过期, 请重新登录')
      const userStore = useUserStore()
      userStore.logout()
      router.push('/login')
    } else if (status === 403) {
      ElMessage.error(msg || '没有访问权限')
    } else {
      ElMessage.error(msg || '网络错误, 请稍后重试')
    }
    return Promise.reject(error)
  }
)

export default request
