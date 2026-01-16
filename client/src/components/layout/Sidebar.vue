<script setup lang="ts">
import { ref } from 'vue'
import { RouterLink, useRoute } from 'vue-router'
import { LayoutDashboard, FileText, ChevronLeft, ChevronRight, Hexagon } from 'lucide-vue-next'

const isCollapsed = ref(false)
const route = useRoute()

const toggleCollapse = () => {
  isCollapsed.value = !isCollapsed.value
}

const navItems = [
  { name: 'Dashboard', path: '/app/dashboard', icon: LayoutDashboard },
  { name: 'Requests', path: '/app/requests', icon: FileText },
]
</script>

<template>
  <aside 
    class="bg-card border-r border-border h-screen transition-all duration-300 ease-in-out flex flex-col"
    :class="[isCollapsed ? 'w-16' : 'w-64']"
  >
    <div class="h-16 flex items-center px-4 border-b border-border">
      <div class="flex items-center gap-2 text-primary font-bold text-xl overflow-hidden whitespace-nowrap">
        <Hexagon class="w-8 h-8 flex-shrink-0" />
        <span class="transition-opacity duration-300" :class="{'opacity-0': isCollapsed}">Kiwi</span>
      </div>
    </div>

    <nav class="flex-1 py-4 px-2 space-y-2">
      <RouterLink 
        v-for="item in navItems" 
        :key="item.path" 
        :to="item.path"
        class="flex items-center gap-3 px-3 py-2 rounded-lg transition-colors group relative"
        :class="[
          route.path.startsWith(item.path) 
            ? 'bg-primary/10 text-primary' 
            : 'text-muted-foreground hover:bg-muted hover:text-foreground'
        ]"
      >
        <component :is="item.icon" class="w-5 h-5 flex-shrink-0" />
        <span 
          class="whitespace-nowrap transition-all duration-300 overflow-hidden" 
          :class="[isCollapsed ? 'w-0 opacity-0' : 'w-auto opacity-100']"
        >
          {{ item.name }}
        </span>
        
        <!-- Tooltip for collapsed state -->
        <div 
          v-if="isCollapsed" 
          class="absolute left-full ml-2 px-2 py-1 bg-popover text-popover-foreground text-sm rounded shadow-md opacity-0 group-hover:opacity-100 transition-opacity whitespace-nowrap z-50 pointer-events-none"
        >
          {{ item.name }}
        </div>
      </RouterLink>
    </nav>

    <div class="p-4 border-t border-border flex justify-end">
      <button 
        @click="toggleCollapse"
        class="p-2 rounded-lg hover:bg-muted text-muted-foreground transition-colors"
      >
        <ChevronRight v-if="isCollapsed" class="w-5 h-5" />
        <ChevronLeft v-else class="w-5 h-5" />
      </button>
    </div>
  </aside>
</template>
