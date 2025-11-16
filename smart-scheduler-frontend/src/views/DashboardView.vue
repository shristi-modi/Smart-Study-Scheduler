<template>
  <div class="max-w-4xl mx-auto">
    <div class="mb-8">
      <h2 class="text-2xl font-semibold mb-4">Add a New Subject</h2>
      <form @submit.prevent="handleAddSubject" class="flex gap-4">
        <input
          v-model="newSubjectName"
          type="text"
          placeholder="Enter new subject name"
          class="flex-grow px-3 py-2 text-white bg-gray-700 border border-gray-600 rounded-md focus:outline-none focus:ring-2 focus:ring-green-500"
          required
        />
        <button
          type="submit"
          class="px-4 py-2 font-semibold text-white bg-green-600 rounded-md hover:bg-green-700"
        >
          Add Subject
        </button>
      </form>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
      <div>
        <h2 class="text-2xl font-semibold mb-4">Your Subjects</h2>
        <div v-if="authStore.subjects.length > 0" class="space-y-4">
          <div
            v-for="subject in authStore.subjects"
            :key="subject.id"
            class="p-4 bg-gray-800 rounded-lg shadow-md flex justify-between items-center"
          >
            <router-link :to="`/subjects/${subject.id}`" class="flex-grow">
              <h3 class="text-xl font-bold">{{ subject.name }}</h3>
            </router-link>
            <div class="flex gap-2">
              <button @click.prevent="handleEditSubject(subject)" class="text-blue-400 hover:text-blue-300">Edit</button>
              <button @click.prevent="handleDeleteSubject(subject.id)" class="text-red-500 hover:text-red-400">Delete</button>
            </div>
          </div>
        </div>
        <p v-else class="mt-4 text-gray-500">You haven't added any subjects yet.</p>
      </div>

      <div>
        <h2 class="text-2xl font-semibold mb-4">Upcoming Revisions</h2>
        <div v-if="authStore.revisions.length > 0" class="space-y-4">
          <div
            v-for="revision in authStore.revisions"
            :key="revision.id"
            class="p-4 bg-gray-800 rounded-lg shadow-md"
          >
            <div class="flex justify-between items-start">
              <div>
                <h3 class="text-xl font-bold">{{ revision.session.subject.name }}</h3>
                <p class="text-gray-400">Due: {{ new Date(revision.revision_date).toLocaleDateString() }}</p>
                <p class="mt-2 text-sm">Topics: {{ revision.session.topics_covered }}</p>
              </div>
              <div v-if="revision.recall_rating" class="text-sm capitalize font-semibold px-2 py-1 rounded-md"
                :class="{
                  'bg-red-500/20 text-red-400': revision.recall_rating === 'hard',
                  'bg-green-500/20 text-green-400': revision.recall_rating === 'easy',
                  'bg-yellow-500/20 text-yellow-400': revision.recall_rating === 'good'
                }">
                {{ revision.recall_rating }}
              </div>
            </div>
            
            <div v-if="revision.status === 'pending'" class="mt-4 pt-4 border-t border-gray-700 flex justify-end gap-2">
              <span class="text-sm text-gray-400 mr-2">How was your recall?</span>
              <button @click="handleRateRevision(revision.id, 'hard')" class="px-3 py-1 text-sm font-semibold bg-red-600 rounded-md hover:bg-red-700">Hard</button>
              <button @click="handleRateRevision(revision.id, 'good')" class="px-3 py-1 text-sm font-semibold bg-yellow-600 rounded-md hover:bg-yellow-700">Good</button>
              <button @click="handleRateRevision(revision.id, 'easy')" class="px-3 py-1 text-sm font-semibold bg-green-600 rounded-md hover:bg-green-700">Easy</button>
            </div>

          </div>
        </div>
        <p v-else class="mt-4 text-gray-500">No upcoming revisions.</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useAuthStore } from '@/stores/auth';

const authStore = useAuthStore();
const newSubjectName = ref('');

onMounted(() => {
  authStore.fetchSubjects();
  authStore.fetchRevisions();
});

const handleAddSubject = () => {
  if (newSubjectName.value.trim()) {
    authStore.addSubject(newSubjectName.value);
    newSubjectName.value = '';
  }
};

const handleEditSubject = (subject) => {
  const newName = prompt("Enter the new name for the subject:", subject.name);
  if (newName && newName.trim() !== "") {
    authStore.updateSubject(subject.id, newName.trim());
  }
};

const handleDeleteSubject = (subjectId) => {
  if (confirm("Are you sure you want to delete this subject? This cannot be undone.")) {
    authStore.deleteSubject(subjectId);
  }
};

const handleRateRevision = (revisionId, rating) => {
  authStore.rateRevision(revisionId, rating);
};
</script>