<template>
  <div class="max-w-4xl mx-auto">
    <h1 class="text-2xl font-semibold mb-4">Your Study Progress</h1>
    <div v-if="chartData.datasets[0].data.length > 0" class="p-6 bg-gray-800 rounded-lg">
      <Bar :data="chartData" :options="chartOptions" />
    </div>
    <p v-else class="text-gray-500">No study sessions with a duration logged yet. Log a session to see your progress.</p>
  </div>
</template>

<script setup>
import { computed, onMounted } from 'vue';
import { useAuthStore } from '@/stores/auth';
import { Bar } from 'vue-chartjs';
import { Chart as ChartJS, Title, Tooltip, Legend, BarElement, CategoryScale, LinearScale } from 'chart.js';

// This is required boilerplate for Chart.js
ChartJS.register(Title, Tooltip, Legend, BarElement, CategoryScale, LinearScale);

const authStore = useAuthStore();

onMounted(() => {
  authStore.fetchProgress();
});

// Format the data from the store into the structure Chart.js expects
const chartData = computed(() => ({
  labels: authStore.progress.map(p => p.subject_name),
  datasets: [
    {
      label: 'Total Minutes Studied',
      backgroundColor: '#10B981', // green-500
      data: authStore.progress.map(p => p.total_minutes)
    }
  ]
}));

const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      labels: { color: '#D1D5DB' } // gray-300
    }
  },
  scales: {
    x: {
      ticks: { color: '#9CA3AF' }, // gray-400
      grid: { color: '#4B5563' } // gray-600
    },
    y: {
      ticks: { color: '#9CA3AF' },
      grid: { color: '#4B5563' }
    }
  }
};
</script>