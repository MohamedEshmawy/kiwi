<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { Users, Clock, CheckCircle2, AlertCircle } from 'lucide-vue-next'
import apiClient from '../api/client'

const stats = ref({
  total_tickets: 0,
  pending_tickets: 0,
  resolved_tickets: 0,
  avg_response_time_minutes: 0
})

interface Activity {
  id: string
  type: string
  description: string
  timestamp: string
}

const activities = ref<Activity[]>([])
const isLoading = ref(true)

onMounted(async () => {
  try {
    const [statsRes, activityRes] = await Promise.all([
      apiClient.get('/stats/dashboard'),
      apiClient.get('/stats/activity')
    ])
    stats.value = statsRes.data
    activities.value = activityRes.data
  } catch (error) {
    console.error('Failed to fetch dashboard data:', error)
  } finally {
    isLoading.value = false
  }
})

const formatTime = (minutes: number) => {
  if (minutes < 60) return `${minutes}m`
  const hours = (minutes / 60).toFixed(1)
  return `${hours}h`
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
  <div class="space-y-8">
    <div class="flex items-center justify-between">
      <h2 class="text-3xl font-bold tracking-tight">Dashboard</h2>
      <div class="text-sm text-muted-foreground">Last updated: Just now</div>
    </div>
    
    <!-- Stats Grid -->
    <div v-if="isLoading" class="grid gap-4 md:grid-cols-2 lg:grid-cols-4 animate-pulse">
      <div v-for="i in 4" :key="i" class="h-28 bg-gray-100 dark:bg-gray-800 rounded-xl"></div>
    </div>
    <div v-else class="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
      <div class="p-6 bg-card rounded-xl border border-border shadow-sm transition-all hover:shadow-md">
        <div class="flex items-center justify-between">
          <h3 class="text-sm font-medium text-muted-foreground">Total Requests</h3>
          <Users class="w-4 h-4 text-muted-foreground" />
        </div>
        <div class="mt-2 flex items-baseline gap-2">
          <span class="text-2xl font-bold">{{ stats.total_tickets }}</span>
        </div>
      </div>

      <div class="p-6 bg-card rounded-xl border border-border shadow-sm transition-all hover:shadow-md">
        <div class="flex items-center justify-between">
          <h3 class="text-sm font-medium text-muted-foreground">Pending</h3>
          <Clock class="w-4 h-4 text-yellow-600" />
        </div>
        <div class="mt-2 flex items-baseline gap-2">
          <span class="text-2xl font-bold text-yellow-600">{{ stats.pending_tickets }}</span>
        </div>
      </div>

      <div class="p-6 bg-card rounded-xl border border-border shadow-sm transition-all hover:shadow-md">
        <div class="flex items-center justify-between">
          <h3 class="text-sm font-medium text-muted-foreground">Resolved</h3>
          <CheckCircle2 class="w-4 h-4 text-green-600" />
        </div>
        <div class="mt-2 flex items-baseline gap-2">
          <span class="text-2xl font-bold text-green-600">{{ stats.resolved_tickets }}</span>
        </div>
      </div>

      <div class="p-6 bg-card rounded-xl border border-border shadow-sm transition-all hover:shadow-md">
        <div class="flex items-center justify-between">
          <h3 class="text-sm font-medium text-muted-foreground">Avg. Response Time</h3>
          <AlertCircle class="w-4 h-4 text-blue-600" />
        </div>
        <div class="mt-2 flex items-baseline gap-2">
          <span class="text-2xl font-bold">{{ formatTime(stats.avg_response_time_minutes) }}</span>
        </div>
      </div>
    </div>

    <div class="grid gap-6 md:grid-cols-7">
      <!-- Recent Activity -->
      <div class="md:col-span-4 bg-card rounded-xl border border-border shadow-sm">
        <div class="p-6 border-b border-border">
          <h3 class="font-semibold text-lg">Recent Activity</h3>
        </div>
        <div class="p-6">
          <div v-if="activities.length === 0" class="text-sm text-muted-foreground text-center py-4">
            No recent activity
          </div>
          <div v-else class="space-y-6">
            <div v-for="activity in activities" :key="activity.id" class="flex gap-4">
              <div class="w-2 h-2 mt-2 rounded-full shrink-0" :class="{
                'bg-blue-500': activity.type === 'ticket_created',
                'bg-green-500': activity.type === 'ticket_updated',
                'bg-purple-500': activity.type === 'comment_added'
              }"></div>
              <div class="space-y-1">
                <p class="text-sm font-medium">{{ activity.description }}</p>
                <p class="text-xs text-muted-foreground">{{ getTimeAgo(activity.timestamp) }}</p>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Quick Actions -->
      <div class="md:col-span-3 bg-card rounded-xl border border-border shadow-sm">
        <div class="p-6 border-b border-border">
          <h3 class="font-semibold text-lg">Quick Actions</h3>
        </div>
        <div class="p-6 space-y-4">
          <button class="w-full flex items-center justify-between p-4 rounded-lg border border-border hover:bg-muted/50 transition-colors group">
            <span class="font-medium text-sm">Create New Ticket</span>
            <span class="text-muted-foreground group-hover:translate-x-1 transition-transform">→</span>
          </button>
          <button class="w-full flex items-center justify-between p-4 rounded-lg border border-border hover:bg-muted/50 transition-colors group">
            <span class="font-medium text-sm">View Reports</span>
            <span class="text-muted-foreground group-hover:translate-x-1 transition-transform">→</span>
          </button>
          <button class="w-full flex items-center justify-between p-4 rounded-lg border border-border hover:bg-muted/50 transition-colors group">
            <span class="font-medium text-sm">Manage Users</span>
            <span class="text-muted-foreground group-hover:translate-x-1 transition-transform">→</span>
          </button>
        </div>
      </div>
    </div>
  </div>
</template>
