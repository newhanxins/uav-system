import { createRouter, createWebHistory } from 'vue-router'
import { useUserStore } from '@/stores/user'
import { showToast } from 'vant'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      redirect: '/home',
    },
    {
      path: '/login',
      name: 'Login',
      component: () => import('@/views/login/index.vue'),
      meta: { public: true, title: '登录' },
    },
    {
      path: '/register',
      name: 'Register',
      component: () => import('@/views/login/register.vue'),
      meta: { public: true, title: '注册' },
    },
    {
      path: '/home',
      name: 'Home',
      component: () => import('@/views/home/index.vue'),
      meta: { title: '首页', keepAlive: true },
    },
    {
      path: '/device',
      name: 'Device',
      component: () => import('@/views/device/index.vue'),
      meta: { title: '无人机', keepAlive: true },
    },
    {
      path: '/device/add',
      name: 'DeviceAdd',
      component: () => import('@/views/device/add.vue'),
      meta: { title: '添加无人机' },
    },
    {
      path: '/device/:id',
      name: 'DeviceDetail',
      component: () => import('@/views/device/detail.vue'),
      meta: { title: '无人机详情' },
    },
    {
      path: '/plan',
      name: 'Plan',
      component: () => import('@/views/plan/index.vue'),
      meta: { title: '飞行计划', keepAlive: true },
    },
    {
      path: '/plan/create',
      name: 'PlanCreate',
      component: () => import('@/views/plan/create.vue'),
      meta: { title: '创建飞行计划' },
    },
    {
      path: '/plan/:id',
      name: 'PlanDetail',
      component: () => import('@/views/plan/detail.vue'),
      meta: { title: '计划详情' },
    },
    {
      path: '/plan/:id/activation',
      name: 'PlanActivation',
      component: () => import('@/views/plan/activation.vue'),
      meta: { title: '飞行激活' },
    },
    {
      path: '/profile',
      name: 'Profile',
      component: () => import('@/views/profile/index.vue'),
      meta: { title: '我的', keepAlive: true },
    },
    {
      path: '/profile/realname',
      name: 'RealName',
      component: () => import('@/views/profile/realname.vue'),
      meta: { title: '实名认证' },
    },
    {
      path: '/profile/password',
      name: 'ChangePassword',
      component: () => import('@/views/profile/password.vue'),
      meta: { title: '修改密码' },
    },
    {
      path: '/profile/settings',
      name: 'Settings',
      component: () => import('@/views/profile/settings.vue'),
      meta: { title: '设置' },
    },
  ],
  scrollBehavior() {
    return { top: 0 }
  },
})

// 路由守卫
router.beforeEach((to, from, next) => {
  const userStore = useUserStore()

  // 设置页面标题
  if (to.meta.title) {
    document.title = to.meta.title as string
  }

  // 公开页面直接放行
  if (to.meta.public) {
    // 已登录用户访问登录页，跳转到首页
    if (userStore.isLoggedIn && (to.path === '/login' || to.path === '/register')) {
      next('/home')
      return
    }
    next()
    return
  }

  // 需要登录的页面
  if (!userStore.isLoggedIn) {
    showToast('请先登录')
    next('/login')
    return
  }

  next()
})

export default router
