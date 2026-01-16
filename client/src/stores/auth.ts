import { defineStore } from 'pinia'
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import apiClient from '../api/client'

export interface User {
  id: string
  email: string
  name: string
  role: string
}

export const useAuthStore = defineStore('auth', () => {
  const isAuthenticated = ref(false)
  const user = ref<User | null>(null)
  const token = ref<string | null>(null)
  const router = useRouter()

  async function login(email: string, password: string) {
    try {
      const response = await apiClient.post('/auth/login', { email, password })
      const { access_token, user: userData } = response.data
      
      token.value = access_token
      user.value = userData
      isAuthenticated.value = true
      
      localStorage.setItem('access_token', access_token)
      localStorage.setItem('user', JSON.stringify(userData))
      
      router.push('/app/dashboard')
    } catch (error) {
      console.error('Login failed:', error)
      throw error
    }
  }

  function logout() {
    isAuthenticated.value = false
    user.value = null
    token.value = null
    localStorage.removeItem('access_token')
    localStorage.removeItem('user')
    router.push('/login')
  }

  function initialize() {
    const savedToken = localStorage.getItem('access_token')
    const savedUser = localStorage.getItem('user')
    
    if (savedToken && savedUser) {
      token.value = savedToken
      user.value = JSON.parse(savedUser)
      isAuthenticated.value = true
    }
  }

  return { isAuthenticated, user, token, login, logout, initialize }
})
