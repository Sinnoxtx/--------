import { createRouter, createWebHistory } from 'vue-router'
import { useUserStore } from '@/stores/user'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/Login.vue'),
    meta: { public: true, title: '登录' }
  },
  {
    path: '/',
    component: () => import('@/layout/Layout.vue'),
    redirect: '/dashboard',
    children: [
      {
        path: 'dashboard',
        name: 'Dashboard',
        component: () => import('@/views/Dashboard.vue'),
        meta: { title: '首页' }
      },
      {
        path: 'class',
        name: 'ClassManage',
        component: () => import('@/views/ClassManage.vue'),
        meta: { title: '班级管理', adminOnly: true }
      },
      {
        path: 'student',
        name: 'StudentManage',
        component: () => import('@/views/StudentManage.vue'),
        meta: { title: '学生管理' }
      }
    ]
  },
  {
    path: '/:pathMatch(.*)*',
    redirect: '/dashboard'
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach((to, from, next) => {
  const userStore = useUserStore()
  if (to.meta.title) {
    document.title = `${to.meta.title} - 学生信息管理系统`
  }

  if (to.meta.public) {
    if (userStore.isLoggedIn && to.path === '/login') {
      return next('/dashboard')
    }
    return next()
  }

  if (!userStore.isLoggedIn) {
    return next('/login')
  }

  if (to.meta.adminOnly && !userStore.isAdmin) {
    return next('/dashboard')
  }

  return next()
})

export default router
