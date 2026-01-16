import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      redirect: '/app/dashboard'
    },
    {
      path: '/login',
      name: 'login',
      component: () => import('../views/LoginView.vue')
    },
    {
      path: '/app',
      component: () => import('../components/layout/AgentLayout.vue'),
      meta: { requiresAuth: true },
      children: [
        {
          path: 'dashboard',
          name: 'dashboard',
          component: () => import('../views/DashboardView.vue')
        },
        {
          path: 'requests',
          name: 'requests',
          component: () => import('../views/RequestsView.vue')
        },
        {
          path: 'requests/:id',
          name: 'ticket-detail',
          component: () => import('../views/TicketDetailView.vue')
        }
      ]
    },
    {
      path: '/portal',
      component: () => import('../views/ClientHomeView.vue') // Simplified layout for client
    }
  ]
})

router.beforeEach((to, _from, next) => {
  const auth = useAuthStore()
  if (to.meta.requiresAuth && !auth.isAuthenticated) {
    next('/login')
  } else {
    next()
  }
})

export default router
