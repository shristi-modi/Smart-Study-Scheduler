<template>
  <div class="max-w-4xl mx-auto">
    <div v-if="authStore.currentSubject">
      <h1 class="text-3xl font-bold text-green-400 mb-4">
        {{ authStore.currentSubject.name }}
      </h1>

      <div class="p-6 bg-gray-800 rounded-lg mb-8">
        <h2 class="text-xl font-semibold mb-4">Log a New Study Session</h2>
        <form @submit.prevent="handleLogSession" class="flex flex-col gap-4">
          <textarea
            v-model="topicsCovered"
            rows="3"
            placeholder="What topics did you cover?"
            class="w-full px-3 py-2 text-white bg-gray-700 border border-gray-600 rounded-md focus:outline-none focus:ring-2 focus:ring-green-500"
            required
          ></textarea>
          <button type="submit" class="px-4 py-2 font-semibold text-white bg-green-600 rounded-md hover:bg-green-700 self-start">
            Log Session
          </button>
        </form>
      </div>
      
      <div>
        <h2 class="text-2xl font-semibold mb-4">Logged Sessions</h2>
        <div v-if="authStore.currentSubject.sessions.length > 0" class="space-y-4">
          <div
            v-for="session in authStore.currentSubject.sessions"
            :key="session.id"
            class="p-4 bg-gray-800 rounded-lg shadow-md flex justify-between items-center"
          >
            <div>
              <p class="font-bold">{{ session.topics_covered }}</p>
              <p class="text-sm text-gray-400">
                Started: {{ new Date(session.start_time).toLocaleString() }}
              </p>
            </div>
            <div class="flex items-center gap-4">
              <button
                v-if="!session.end_time"
                @click="handleCompleteSession(session.id)"
                class="px-3 py-1 text-sm font-semibold text-white bg-blue-600 rounded-md hover:bg-blue-700"
              >
                Complete
              </button>
              <span v-else class="text-sm text-green-400">Completed</span>
              <button @click="handleEditSession(session)" class="text-blue-400 hover:text-blue-300 text-sm">Edit</button>
              <button @click="handleDeleteSession(session.id)" class="text-red-500 hover:text-red-400 text-sm">Delete</button>
            </div>
          </div>
        </div>
        <p v-else class="text-gray-500">No sessions logged for this subject yet.</p>
      </div>
    </div>
    <div v-else>
      <p>Loading subject details...</p>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { useAuthStore } from '@/stores/auth';

const route = useRoute();
const router = useRouter();
const authStore = useAuthStore();
const subjectId = route.params.id;
const topicsCovered = ref('');

onMounted(() => {
  authStore.fetchSubjectDetails(subjectId);
});

const handleLogSession = async () => {
  if (!topicsCovered.value.trim()) return;
  await authStore.logStudySession(subjectId, topicsCovered.value);
  topicsCovered.value = '';
};

const handleCompleteSession = async (sessionId) => {
  await authStore.completeStudySession(sessionId);
};

// Add these new handler functions
const handleEditSession = async (session) => {
  const newTopics = prompt("Enter the new topics covered:", session.topics_covered);
  if (newTopics && newTopics.trim() !== "") {
    await authStore.updateStudySession(session.id, newTopics.trim());
  }
};

const handleDeleteSession = async (sessionId) => {
  if (confirm("Are you sure you want to delete this session? This will also delete its revision schedule.")) {
    await authStore.deleteStudySession(sessionId);
  }
};
</script>