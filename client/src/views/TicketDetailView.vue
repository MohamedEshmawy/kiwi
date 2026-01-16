<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ArrowLeft, Send, Paperclip, Clock, AlertCircle, User } from 'lucide-vue-next'
import apiClient from '../api/client'

const route = useRoute()
const router = useRouter()
const ticketId = route.params.id as string

interface User {
  id: string
  email: string
  name: string
  role: string
}

interface Message {
  id: string
  author: User
  content: string
  created_at: string
}

interface Ticket {
  id: string
  subject: string
  requester: User
  assignee?: User
  status: string
  priority: string
  created_at: string
  description: string
}

const ticket = ref<Ticket | null>(null)
const messages = ref<Message[]>([])
const isLoading = ref(true)
const replyText = ref('')
const isSending = ref(false)

const fetchTicket = async () => {
  try {
    const [ticketRes, messagesRes] = await Promise.all([
      apiClient.get(`/tickets/${ticketId}`),
      apiClient.get(`/tickets/${ticketId}/messages`)
    ])
    ticket.value = ticketRes.data
    messages.value = messagesRes.data
  } catch (error) {
    console.error('Failed to fetch ticket or messages:', error)
    if ((error as any).response?.status === 404) {
      router.push('/app/requests')
    }
  } finally {
    isLoading.value = false
  }
}

onMounted(fetchTicket)

const goBack = () => {
  router.push('/app/requests')
}

const submitReply = async () => {
  if (!replyText.value.trim() || isSending.value) return
  
  isSending.value = true
  try {
    await apiClient.post(`/tickets/${ticketId}/messages`, {
      content: replyText.value,
      is_internal: false // For now defaulting to public
    })
    replyText.value = ''
    await fetchTicket() // Refresh ticket to show new message
  } catch (error) {
    console.error('Failed to send reply:', error)
  } finally {
    isSending.value = false
  }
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
  <div class="h-full flex flex-col bg-background">
    <div v-if="isLoading" class="flex-1 flex items-center justify-center">
      <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-primary"></div>
    </div>
    
    <div v-else-if="!ticket" class="flex-1 flex flex-col items-center justify-center space-y-4">
      <h2 class="text-xl font-semibold">Ticket not found</h2>
      <button @click="goBack" class="text-primary hover:underline">Return to requests</button>
    </div>

    <template v-else>
      <!-- Header -->
      <div class="border-b border-border p-4 flex items-center gap-4 bg-card/50">
        <button 
          @click="goBack"
          class="p-2 hover:bg-muted rounded-full transition-colors"
        >
          <ArrowLeft class="w-5 h-5 text-muted-foreground" />
        </button>
        <div class="flex-1">
          <h1 class="text-xl font-bold flex items-center gap-3">
            {{ ticket.subject }}
            <span :class="['px-2.5 py-0.5 rounded-full text-xs font-medium', 
              ticket.status === 'Open' ? 'bg-blue-100 text-blue-700 dark:bg-blue-900/30 dark:text-blue-300' :
              ticket.status === 'InProgress' ? 'bg-yellow-100 text-yellow-700 dark:bg-yellow-900/30 dark:text-yellow-300' :
              ticket.status === 'Resolved' ? 'bg-green-100 text-green-700 dark:bg-green-900/30 dark:text-green-300' :
              'bg-slate-100 text-slate-700'
            ]">
              {{ ticket.status }}
            </span>
          </h1>
          <div class="flex items-center gap-4 text-sm text-muted-foreground mt-1">
            <span class="font-mono">{{ ticket.id }}</span>
            <span>•</span>
            <span class="flex items-center gap-1">
              <User class="w-3 h-3" /> {{ ticket.requester.name }}
            </span>
            <span>•</span>
            <span class="flex items-center gap-1">
              <Clock class="w-3 h-3" /> {{ getTimeAgo(ticket.created_at) }}
            </span>
          </div>
        </div>
        <div class="flex items-center gap-2">
           <span :class="['flex items-center gap-1.5 text-sm font-medium px-3 py-1 rounded-md',
              ticket.priority === 'Critical' ? 'text-red-600 bg-red-50 dark:bg-red-900/20' :
              ticket.priority === 'High' ? 'text-orange-600 bg-orange-50 dark:bg-orange-900/20' :
              ticket.priority === 'Medium' ? 'text-yellow-600 bg-yellow-50 dark:bg-yellow-900/20' :
              'text-slate-500 bg-slate-50 dark:bg-slate-900/20'
           ]">
              <AlertCircle class="w-4 h-4" />
              {{ ticket.priority }} Priority
            </span>
        </div>
      </div>

      <div class="flex-1 flex overflow-hidden">
        <!-- Main Content / Conversation -->
        <div class="flex-1 flex flex-col overflow-hidden">
          <div class="flex-1 overflow-y-auto p-6 space-y-6">
            
            <!-- Original Issue -->
            <div class="bg-card border border-border rounded-xl p-6 shadow-sm">
              <div class="flex items-start gap-4">
                <div class="w-10 h-10 rounded-full bg-primary/10 flex items-center justify-center text-primary font-bold shrink-0">
                  {{ ticket.requester.name.charAt(0) }}
                </div>
                <div class="flex-1 space-y-2">
                   <div class="flex items-center justify-between">
                      <span class="font-semibold">{{ ticket.requester.name }}</span>
                      <span class="text-xs text-muted-foreground">{{ getTimeAgo(ticket.created_at) }}</span>
                   </div>
                   <p class="text-foreground/90 leading-relaxed whitespace-pre-wrap">{{ ticket.description }}</p>
                </div>
              </div>
            </div>

            <!-- History/Thread -->
            <div v-for="item in messages" :key="item.id" class="flex gap-4" :class="{'justify-end': item.author.role === 'agent'}">
              <div 
                class="max-w-[80%]"
                :class="item.author.role === 'agent' ? 'flex flex-row-reverse gap-4' : 'flex gap-4'"
              >
                 <!-- Avatar -->
                 <div 
                  class="w-8 h-8 rounded-full flex items-center justify-center text-xs font-bold shrink-0"
                  :class="item.author.role === 'agent' ? 'bg-primary text-primary-foreground' : 'bg-muted text-muted-foreground'"
                 >
                    {{ item.author.name.charAt(0) }}
                 </div>

                 <!-- Message Bubble -->
                 <div 
                    class="rounded-xl p-4 shadow-sm"
                    :class="item.author.role === 'agent' ? 'bg-primary text-primary-foreground' : 'bg-card border border-border'"
                 >
                    <div class="flex items-baseline justify-between gap-4 mb-1">
                       <span class="font-semibold text-xs opacity-90">{{ item.author.name }}</span>
                       <span class="text-[10px] opacity-70">{{ getTimeAgo(item.created_at) }}</span>
                    </div>
                    <p class="text-sm leading-relaxed whitespace-pre-wrap">{{ item.content }}</p>
                 </div>
              </div>
            </div>

          </div>

          <!-- Reply Box -->
          <div class="p-4 border-t border-border bg-card/30">
            <div class="bg-card border border-border rounded-xl shadow-sm overflow-hidden focus-within:ring-2 focus-within:ring-primary/20 transition-shadow">
              <textarea 
                v-model="replyText"
                placeholder="Type your reply here..."
                class="w-full p-4 bg-transparent border-none resize-none focus:outline-none min-h-[100px]"
                :disabled="isSending"
              ></textarea>
              <div class="flex items-center justify-between px-4 py-3 border-t border-border bg-muted/30">
                <button class="p-2 text-muted-foreground hover:text-foreground hover:bg-muted rounded-lg transition-colors">
                  <Paperclip class="w-5 h-5" />
                </button>
                <div class="flex items-center gap-2">
                   <button 
                    class="px-3 py-1.5 text-sm font-medium text-muted-foreground hover:text-foreground transition-colors"
                   >
                     Save as Internal Note
                   </button>
                   <button 
                    @click="submitReply"
                    class="bg-primary text-primary-foreground px-4 py-2 rounded-lg hover:bg-primary/90 transition-colors flex items-center gap-2 font-medium text-sm disabled:opacity-50 disabled:cursor-not-allowed"
                    :disabled="!replyText.trim() || isSending"
                   >
                     <Send class="w-4 h-4" v-if="!isSending" />
                     <div v-else class="w-4 h-4 border-2 border-white/30 border-t-white rounded-full animate-spin"></div>
                     {{ isSending ? 'Sending...' : 'Send Reply' }}
                   </button>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Right Sidebar (Context/Properties) -->
        <div class="w-80 border-l border-border bg-card/20 hidden xl:block p-6 space-y-6 overflow-y-auto">
           <div>
              <h3 class="font-semibold mb-4 text-sm uppercase tracking-wider text-muted-foreground">Properties</h3>
              <div class="space-y-4">
                <div class="grid grid-cols-[100px_1fr] items-center gap-2 text-sm">
                  <span class="text-muted-foreground">Status</span>
                  <select v-model="ticket.status" class="bg-card border border-border rounded px-2 py-1 text-sm focus:outline-none focus:ring-1 focus:ring-primary">
                    <option>Open</option>
                    <option>InProgress</option>
                    <option>Resolved</option>
                    <option>Closed</option>
                  </select>
                </div>
                <div class="grid grid-cols-[100px_1fr] items-center gap-2 text-sm">
                  <span class="text-muted-foreground">Priority</span>
                  <select v-model="ticket.priority" class="bg-card border border-border rounded px-2 py-1 text-sm focus:outline-none focus:ring-1 focus:ring-primary">
                    <option>Low</option>
                    <option>Medium</option>
                    <option>High</option>
                    <option>Critical</option>
                  </select>
                </div>
                <div class="grid grid-cols-[100px_1fr] items-center gap-2 text-sm">
                  <span class="text-muted-foreground">Assignee</span>
                  <div class="flex items-center gap-2">
                    <div class="w-6 h-6 rounded-full bg-primary/20 flex items-center justify-center text-xs text-primary font-bold">Y</div>
                    <span>You</span>
                  </div>
                </div>
              </div>
           </div>

           <div class="pt-6 border-t border-border">
               <h3 class="font-semibold mb-4 text-sm uppercase tracking-wider text-muted-foreground">Client Info</h3>
               <div class="flex items-center gap-3 mb-4">
                 <div class="w-10 h-10 rounded-full bg-indigo-100 flex items-center justify-center text-indigo-700 font-bold">
                   {{ ticket.requester.name.charAt(0) }}
                 </div>
                 <div>
                   <div class="font-medium">{{ ticket.requester.name }}</div>
                   <div class="text-xs text-muted-foreground">{{ ticket.requester.email }}</div>
                 </div>
               </div>
               <div class="text-sm space-y-2 text-muted-foreground">
                 <p>Timezone: GMT-5</p>
                 <p>Language: English</p>
               </div>
           </div>
        </div>
      </div>
    </template>
  </div>
</template>
