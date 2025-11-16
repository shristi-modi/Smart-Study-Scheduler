<template>
  <div class="max-w-4xl mx-auto">
    <h1 class="text-2xl font-semibold mb-4">Revision Calendar</h1>
    
    <vue-cal
      class="vuecal--dark-theme vuecal--full-height-delete"
      :events="calendarEvents"
      active-view="month"
      :disable-views="['years', 'year', 'day']"
      style="height: 600px"
    />

  </div>
</template>

<script setup>
import { computed, onMounted } from 'vue';
import VueCal from 'vue-cal';
import 'vue-cal/dist/vuecal.css'; // Import the CSS for vue-cal
import { useAuthStore } from '@/stores/auth';

const authStore = useAuthStore();

onMounted(() => {
  authStore.fetchRevisions();
});

// Format the revision data for vue-cal
const calendarEvents = computed(() => {
  return authStore.revisions.map(revision => ({
    start: revision.revision_date.split('T')[0],
    end: revision.revision_date.split('T')[0],
    title: `Revise: ${revision.session.subject.name}`,
    class: 'revision-event' // Custom class for styling
  }));
});
</script>

<style>
/* Custom styles for vue-cal dark theme */
.vuecal__menu {
  background-color: #374151; /* gray-700 */
}
.vuecal__title button {
  color: #fff;
}
.vuecal__view-btn {
  color: #9ca3af; /* gray-400 */
}
.vuecal__view-btn--active {
  color: #10B981; /* green-500 */
}
.vuecal__arrow {
  color: #fff;
}

/* Your existing event styling */
.vuecal__event.revision-event {
  background-color: rgba(16, 185, 129, 0.8); /* green-600 with opacity */
  border: 1px solid rgb(16, 185, 129);
  color: #fff;
}
</style>