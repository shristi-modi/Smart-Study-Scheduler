<template>
  <div class="bg-gray-900 text-white min-h-screen">
    <Navbar />
    <main class="p-8">
      <router-view />
    </main>
  </div>
</template>

<script setup>
// This part was missing. It imports the Navbar component.
import Navbar from '@/components/Navbar.vue';
</script>