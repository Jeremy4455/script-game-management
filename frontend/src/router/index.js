import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const routes = [
  {
    path: '/',
    component: () => import('@/layouts/MainLayout.vue'),
    children: [
      { path: '', name: 'Home', component: () => import('@/pages/Home.vue') },
      { path: 'scripts', name: 'ScriptLibrary', component: () => import('@/pages/ScriptLibrary.vue') },
      { path: 'scripts/:id', name: 'ScriptDetail', component: () => import('@/pages/ScriptDetail.vue') },
      { path: 'sessions', name: 'OpenSessions', component: () => import('@/pages/OpenSessions.vue') },
      {
        path: 'player',
        meta: { requiresAuth: true },
        children: [
          { path: 'bookings', name: 'MyBookings', component: () => import('@/pages/MyBookings.vue') },
          { path: 'records', name: 'MyRecords', component: () => import('@/pages/MyRecords.vue') },
        ]
      },
    ]
  },
  {
    path: '/admin',
    component: () => import('@/layouts/AdminLayout.vue'),
    meta: { requiresAdmin: true },
    children: [
      { path: '', name: 'AdminDashboard', component: () => import('@/pages/admin/Dashboard.vue') },
      { path: 'sessions', name: 'AdminSessions', component: () => import('@/pages/admin/Sessions.vue') },
      { path: 'bookings', name: 'AdminBookings', component: () => import('@/pages/admin/Bookings.vue') },
      { path: 'rooms', name: 'AdminRooms', component: () => import('@/pages/admin/Rooms.vue') },
      { path: 'dm', name: 'AdminDM', component: () => import('@/pages/admin/DM.vue') },
    ]
  },
  { path: '/login', name: 'Login', component: () => import('@/pages/Login.vue') },
  { path: '/register', name: 'Register', component: () => import('@/pages/Register.vue') },
  { path: '/customer-service', name: 'CustomerService', component: () => import('@/pages/CustomerService.vue') },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.beforeEach((to, from, next) => {
  const auth = useAuthStore()
  if (to.meta.requiresAuth && !auth.isLoggedIn) {
    next({ name: 'Login', query: { redirect: to.fullPath } })
  } else if (to.meta.requiresAdmin && auth.role !== 'admin') {
    next({ name: 'Home' })
  } else {
    next()
  }
})

export default router
