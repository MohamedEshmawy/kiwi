<script setup lang="ts">
import { RouterLink } from 'vue-router'
import { PlusCircle, Hexagon } from 'lucide-vue-next'
</script>

<template>
  <div class="min-h-screen bg-gray-50 dark:bg-gray-950">
    <header class="bg-white dark:bg-gray-900 border-b border-gray-200 dark:border-gray-800">
      <div class="container mx-auto px-4 h-16 flex items-center justify-between">
        <div class="flex items-center gap-2 font-bold text-xl text-primary">
          <Hexagon class="w-6 h-6" />
          <span>Kiwi Help Center</span>
        </div>
        <RouterLink to="/login" class="text-sm font-medium hover:text-primary transition-colors">
          Agent Login
        </RouterLink>
      </div>
    </header>

    <main class="container mx-auto px-4 py-12">
      <div class="max-w-3xl mx-auto text-center space-y-8">
        <h1 class="text-4xl font-bold tracking-tight text-gray-900 dark:text-gray-100">
          How can we help you today?
        </h1>
        
        <div class="grid md:grid-cols-2 gap-6 mt-12">
          <button class="p-8 bg-white dark:bg-gray-900 rounded-2xl border border-gray-200 dark:border-gray-800 shadow-sm hover:shadow-md hover:border-primary/50 transition-all group text-left">
            <div class="p-3 bg-primary/10 rounded-xl w-fit mb-4 group-hover:bg-primary/20 transition-colors">
              <PlusCircle class="w-8 h-8 text-primary" />
            </div>
            <h3 class="text-xl font-semibold mb-2">Submit a Request</h3>
            <p class="text-muted-foreground">Raise a new ticket for support or feature requests.</p>
          </button>
          
          <button class="p-8 bg-white dark:bg-gray-900 rounded-2xl border border-gray-200 dark:border-gray-800 shadow-sm hover:shadow-md hover:border-primary/50 transition-all group text-left">
            <div class="p-3 bg-blue-500/10 rounded-xl w-fit mb-4 group-hover:bg-blue-500/20 transition-colors">
              <Hexagon class="w-8 h-8 text-blue-600 dark:text-blue-400" />
            </div>
            <h3 class="text-xl font-semibold mb-2">Check Status</h3>
            <p class="text-muted-foreground">View the progress of your existing tickets.</p>
          </button>
        </div>
      </div>
    </main>
  </div>
</template>
