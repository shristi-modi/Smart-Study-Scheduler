<template>
  <div class="flex items-center justify-center min-h-screen bg-gray-900">
    <div class="w-full max-w-md p-8 space-y-6 bg-gray-800 rounded-lg shadow-md">
      <h1 class="text-3xl font-bold text-center text-white">Create Account</h1>
      <form @submit.prevent="handleSignup" class="space-y-6">
        <div>
          <label for="username" class="text-sm font-medium text-gray-300">Username</label>
          <input
            v-model="username"
            type="text"
            id="username"
            class="w-full px-3 py-2 mt-1 text-white bg-gray-700 border border-gray-600 rounded-md focus:outline-none focus:ring-2 focus:ring-green-500"
            required
          />
        </div>
        <div>
          <label for="email" class="text-sm font-medium text-gray-300">Email</label>
          <input
            v-model="email"
            type="email"
            id="email"
            class="w-full px-3 py-2 mt-1 text-white bg-gray-700 border border-gray-600 rounded-md focus:outline-none focus:ring-2 focus:ring-green-500"
            required
          />
        </div>
        <div>
          <label for="password" class="text-sm font-medium text-gray-300">Password</label>
          <input
            v-model="password"
            type="password"
            id="password"
            class="w-full px-3 py-2 mt-1 text-white bg-gray-700 border border-gray-600 rounded-md focus:outline-none focus:ring-2 focus:ring-green-500"
            required
          />
        </div>
        <button
          type="submit"
          class="w-full py-2 font-semibold text-white bg-green-600 rounded-md hover:bg-green-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-green-500"
        >
          Create Account
        </button>
      </form>
       <p class="text-sm text-center text-gray-400">
        Already have an account?
        <router-link to="/" class="font-medium text-green-400 hover:underline">
          Login
        </router-link>
      </p>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import { useAuthStore } from '@/stores/auth';
import { useRouter } from 'vue-router';

const username = ref('');
const email = ref(''); // Add ref for email
const password = ref('');
const authStore = useAuthStore();
const router = useRouter();

const handleSignup = async () => {
  try {
    // Pass email to the signup action
    await authStore.signup(username.value, email.value, password.value);
    alert('Signup successful! Please log in.');
    router.push('/');
  } catch (error) {
    alert('Signup failed. Username or email might already be taken.');
  }
};
</script>