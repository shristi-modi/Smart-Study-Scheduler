<template>
  <nav class="bg-gray-800 shadow-lg">
    <div class="max-w-4xl mx-auto px-8">
      <div class="flex justify-between items-center h-16">
        <div class="flex items-center gap-8">
          <router-link to="/dashboard" class="text-2xl font-bold text-green-400">
            Smart Scheduler
          </router-link>
          <div class="flex gap-4">
  <router-link to="/dashboard" class="...">Dashboard</router-link>
  <router-link to="/calendar" class="...">Calendar</router-link>
  <router-link to="/progress" class="text-gray-300 hover:text-white px-3 py-2 rounded-md text-sm font-medium">Progress</router-link>
</div>
        </div>
        
        <div v-if="authStore.user" class="flex items-center gap-4">
          <span class="text-gray-300 text-sm">{{ authStore.user.username }}</span>
          <button @click="handleLogout" class="px-3 py-1 text-sm font-semibold text-white bg-red-600 rounded-md hover:bg-red-700">
            Logout
          </button>
        </div>
        
      </div>
    </div>
  </nav>
</template>

<script setup>
import { useAuthStore } from '@/stores/auth';
import { useRouter } from 'vue-router';

const authStore = useAuthStore();
const router = useRouter();

const handleLogout = () => {
  authStore.logout();
  router.push('/login');
};
</script>