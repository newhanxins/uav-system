import { createRouter, createWebHistory } from 'vue-router'
import { useAdminStore } from '@/stores/admin'
import { ElMessage } from 'element-plus'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/login',
      name: 'Login',
      component: () => import('@/views/login/index.vue'),
      meta: { public: true, title: '管理员登录' },
    },
    {
      path: '/',
      name: 'Layout',
      component: () => import('@/views/layout/index.vue'),
      redirect: '/dashboard',
      children: [
        {
          path: 'dashboard',
          name: 'Dashboard',
          component: () => import('@/views/dashboard/index.vue'),
          meta: { title: '数据概览', icon: 'Odometer' },
        },
        {
          path: 'users',
          name: 'Users',
          component: () => import('@/views/users/index.vue'),
          meta: { title: '用户管理', icon: 'User' },
        },
        {
          path: 'devices',
          name: 'Devices',
          component: () => import('@/views/devices/index.vue'),
          meta: { title: '设备管理', icon: 'SetUp' },
        },
        {
          path: 'plans',
          name: 'Plans',
          component: () => import('@/views/plans/index.vue'),
          meta: { title: '飞行计划', icon: 'MapLocation' },
        },
        {
          path: 'settings',
          name: 'Settings',
          component: () => import('@/views/settings/index.vue'),
          meta: { title: '系统设置', icon: 'Setting' },
        },
      ],
    },
    {
      path: '/:pathMatch(.*)*',
      name: 'NotFound',
      component: () => import('@/views/error/404.vue'),
      meta: { title: '页面不存在' },
    },
  ],
})

router.beforeEach((to, from, next) => {
  const adminStore = useAdminStore()

  if (to.meta.title) {
    document.title = `${to.meta.title} - 无人机飞行申请系统`
  }

  if (to.meta.public) {
    if (adminStore.isLoggedIn && to.path === '/login') {
      next('/dashboard')
      return
    }
    next()
    return
  }

  if (!adminStore.isLoggedIn) {
    ElMessage.warning('请先登录')
    next('/login')
    return
  }

  next()
})

export default router
