<script setup lang="ts">
import { RouterView } from 'vue-router'
import Sidebar from './Sidebar.vue'
import { useAuthStore } from '../../stores/auth'

const auth = useAuthStore()
</script>

<template>
  <div class="flex h-screen bg-background overflow-hidden">
    <Sidebar />
    <main class="flex-1 flex flex-col overflow-hidden">
      <header class="h-16 border-b border-border flex items-center justify-between px-6 bg-card/50 backdrop-blur-sm">
        <h1 class="text-lg font-semibold">Workspace</h1>
        <div class="flex items-center gap-4">
          <span class="text-sm text-muted-foreground">Welcome, {{ auth.user?.name }}</span>
          <button 
            @click="auth.logout()"
            class="text-sm text-red-500 hover:text-red-600 transition-colors"
          >
            Logout
          </button>
        </div>
      </header>
      <div class="flex-1 overflow-auto p-6">
        <RouterView v-slot="{ Component }">
          <transition name="fade" mode="out-in">
            <component :is="Component" />
          </transition>
        </RouterView>
      </div>
    </main>
  </div>
</template>

<style scoped>
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.2s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>
