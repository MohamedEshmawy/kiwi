<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { Search, Filter, MoreVertical, AlertCircle } from 'lucide-vue-next'
import { useRouter } from 'vue-router'
import apiClient from '../api/client'

interface User {
  id: string
  email: string
  name: string
}

interface Ticket {
  id: string
  subject: string
  requester: User
  status: string
  priority: string
  created_at: string
}

const tickets = ref<Ticket[]>([])
const isLoading = ref(true)
const router = useRouter()

onMounted(async () => {
  try {
    const response = await apiClient.get('/tickets')
    tickets.value = response.data
  } catch (error) {
    console.error('Failed to fetch tickets:', error)
  } finally {
    isLoading.value = false
  }
})

const getStatusColor = (status: string) => {
  switch (status) {
    case 'Open': return 'bg-blue-100 text-blue-700 dark:bg-blue-900/30 dark:text-blue-300'
    case 'InProgress': return 'bg-yellow-100 text-yellow-700 dark:bg-yellow-900/30 dark:text-yellow-300'
    case 'Resolved': return 'bg-green-100 text-green-700 dark:bg-green-900/30 dark:text-green-300'
    case 'Closed': return 'bg-slate-100 text-slate-700 dark:bg-slate-800 dark:text-slate-300'
    default: return 'bg-gray-100 text-gray-700'
  }
}

const getPriorityColor = (priority: string) => {
  switch (priority) {
    case 'Critical': return 'text-red-600'
    case 'High': return 'text-orange-600'
    case 'Medium': return 'text-yellow-600'
    case 'Low': return 'text-slate-500'
    default: return 'text-slate-500'
  }
}

const openTicket = (id: string) => {
  router.push({ name: 'ticket-detail', params: { id } })
}

const getTimeAgo = (timestamp: string) => {
  const date = new Date(timestamp)
  const now = new Date()
  const diffInMinutes = Math.floor((now.getTime() - date.getTime()) / (1000 * 60))
  
  if (diffInMinutes < 1) return 'Just now'
  if (diffInMinutes < 60) return `${diffInMinutes}m ago`
  const diffInHours = Math.floor(diffInMinutes / 60)
  if (diffInHours < 24) return `${diffInHours}h ago`
  return date.toLocaleDateString()
}
</script>

<template>
  <div class="space-y-6">
    <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
      <h2 class="text-3xl font-bold tracking-tight">Requests</h2>
      <button class="bg-primary text-primary-foreground px-4 py-2 rounded-lg hover:bg-primary/90 transition-colors shadow-sm">
        New Request
      </button>
    </div>

    <!-- Filters and Search -->
    <div class="flex flex-col sm:flex-row gap-4">
      <div class="relative flex-1">
        <Search class="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-muted-foreground" />
        <input 
          type="text" 
          placeholder="Search requests..." 
          class="w-full pl-9 pr-4 py-2 bg-card border border-border rounded-lg focus:outline-none focus:ring-2 focus:ring-ring"
        >
      </div>
      <button class="flex items-center gap-2 px-4 py-2 bg-card border border-border rounded-lg hover:bg-muted transition-colors text-sm font-medium">
        <Filter class="w-4 h-4" />
        Filters
      </button>
    </div>

    <!-- Ticket Table -->
    <div class="bg-card rounded-xl border border-border shadow-sm overflow-hidden">
      <div class="overflow-x-auto">
        <table class="w-full text-sm text-left">
          <thead class="bg-muted/50 text-muted-foreground font-medium border-b border-border">
            <tr>
              <th class="px-6 py-3 w-[100px]">ID</th>
              <th class="px-6 py-3">Subject</th>
              <th class="px-6 py-3">Requester</th>
              <th class="px-6 py-3">Status</th>
              <th class="px-6 py-3">Priority</th>
              <th class="px-6 py-3">Created</th>
              <th class="px-6 py-3 w-[50px]"></th>
            </tr>
          </thead>
          <tbody class="divide-y divide-border">
            <tr v-if="isLoading" v-for="i in 5" :key="i" class="animate-pulse">
              <td colspan="7" class="px-6 py-4"><div class="h-4 bg-gray-100 dark:bg-gray-800 rounded w-full"></div></td>
            </tr>
            <tr v-else-if="tickets.length === 0">
              <td colspan="7" class="px-6 py-12 text-center text-muted-foreground">No requests found</td>
            </tr>
            <tr 
              v-else
              v-for="ticket in tickets" 
              :key="ticket.id" 
              class="hover:bg-muted/50 transition-colors cursor-pointer"
              @click="openTicket(ticket.id)"
            >
              <td class="px-6 py-4 font-mono text-xs text-muted-foreground">{{ ticket.id }}</td>
              <td class="px-6 py-4 font-medium text-foreground">{{ ticket.subject }}</td>
              <td class="px-6 py-4 text-muted-foreground">{{ ticket.requester.name }}</td>
              <td class="px-6 py-4">
                <span :class="['px-2.5 py-0.5 rounded-full text-xs font-medium', getStatusColor(ticket.status)]">
                  {{ ticket.status }}
                </span>
              </td>
              <td class="px-6 py-4">
                <div class="flex items-center gap-1.5 font-medium" :class="getPriorityColor(ticket.priority)">
                  <AlertCircle class="w-3.5 h-3.5" v-if="ticket.priority === 'Critical' || ticket.priority === 'High'" />
                  {{ ticket.priority }}
                </div>
              </td>
              <td class="px-6 py-4 text-muted-foreground">{{ getTimeAgo(ticket.created_at) }}</td>
              <td class="px-6 py-4 text-right">
                <button class="text-muted-foreground hover:text-foreground p-1 rounded-md hover:bg-muted transition-colors" @click.stop>
                  <MoreVertical class="w-4 h-4" />
                </button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
      <!-- Pagination Mockup -->
      <div class="px-6 py-4 border-t border-border flex items-center justify-between text-sm text-muted-foreground">
        <span>Showing 1-6 of 24 requests</span>
        <div class="flex gap-2">
          <button class="px-3 py-1 border border-border rounded hover:bg-muted disabled:opacity-50" disabled>Previous</button>
          <button class="px-3 py-1 border border-border rounded hover:bg-muted">Next</button>
        </div>
      </div>
    </div>
  </div>
</template>
