<script setup lang="ts">
import { ref } from 'vue'
import { useAuthStore } from '../stores/auth'
import { Hexagon } from 'lucide-vue-next'

const auth = useAuthStore()
const email = ref('')
const password = ref('')
const error = ref('')
const isLoading = ref(false)

const handleLogin = async () => {
  if (!email.value || !password.value) {
    error.value = 'Please enter both email and password'
    return
  }

  error.value = ''
  isLoading.value = true
  try {
    await auth.login(email.value, password.value)
  } catch (e: any) {
    error.value = e.response?.data?.detail || 'Login failed. Please check your credentials.'
  } finally {
    isLoading.value = false
  }
}
</script>

<template>
  <div class="min-h-screen flex items-center justify-center bg-gray-50 dark:bg-gray-950 p-4">
    <div class="w-full max-w-md bg-white dark:bg-gray-900 rounded-2xl shadow-xl overflow-hidden border border-gray-100 dark:border-gray-800">
      <div class="p-8">
        <div class="flex justify-center mb-6">
          <div class="p-3 bg-primary/10 rounded-xl">
            <Hexagon class="w-10 h-10 text-primary" />
          </div>
        </div>
        
        <h2 class="text-2xl font-bold text-center mb-2">Welcome Back</h2>
        <p class="text-muted-foreground text-center mb-8">Sign in to access your dashboard</p>
        
        <div v-if="error" class="mb-4 p-3 rounded-lg bg-red-50 dark:bg-red-900/20 text-red-600 dark:text-red-400 text-sm border border-red-100 dark:border-red-900/30">
          {{ error }}
        </div>
        
        <form @submit.prevent="handleLogin" class="space-y-4">
          <div>
            <label class="block text-sm font-medium mb-1.5 ml-1">Email Address</label>
            <input 
              v-model="email"
              type="email" 
              class="w-full px-4 py-2.5 rounded-lg border border-gray-200 dark:border-gray-800 bg-transparent focus:ring-2 focus:ring-primary/20 focus:border-primary transition-all outline-none"
              placeholder="agent@example.com"
              required
            />
          </div>
          
          <div>
            <label class="block text-sm font-medium mb-1.5 ml-1">Password</label>
            <input 
              v-model="password"
              type="password" 
              class="w-full px-4 py-2.5 rounded-lg border border-gray-200 dark:border-gray-800 bg-transparent focus:ring-2 focus:ring-primary/20 focus:border-primary transition-all outline-none"
              placeholder="••••••••"
              required
            />
          </div>
          
          <button 
            type="submit"
            :disabled="isLoading"
            class="w-full bg-primary text-primary-foreground font-medium py-2.5 rounded-lg hover:bg-primary/90 transition-all shadow-lg shadow-primary/20 mt-2 disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center gap-2"
          >
            <span v-if="isLoading">Signing In...</span>
            <span v-else>Sign In</span>
          </button>
        </form>
      </div>
      
      <div class="px-8 py-4 bg-gray-50 dark:bg-gray-900/50 border-t border-gray-100 dark:border-gray-800 text-center">
        <p class="text-sm text-muted-foreground">
          Are you a client? 
          <RouterLink to="/portal" class="text-primary hover:underline font-medium">Go to Portal</RouterLink>
        </p>
      </div>
    </div>
  </div>
</template>
