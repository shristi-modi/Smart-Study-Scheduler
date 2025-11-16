// src/router/index.js
import { createRouter, createWebHistory } from 'vue-router'
import LoginView from '../views/LoginView.vue'
import SignupView from '../views/SignupView.vue'
import DashboardView from '../views/DashboardView.vue'
import SubjectDetailView from '../views/SubjectDetailView.vue'
import AppLayout from '../layouts/AppLayout.vue'
import CalendarView from '../views/CalendarView.vue';
import ProgressView from '../views/ProgressView.vue'; 

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/login',
      name: 'login',
      component: LoginView
    },
    {
      path: '/signup',
      name: 'signup',
      component: SignupView
    },
    // The AppLayout now handles the root path
    {
      path: '/',
      component: AppLayout,
      // Add a meta field to protect these routes
      meta: { requiresAuth: true },
      children: [
        // Child paths are now relative (no leading slash)
        {
          path: 'dashboard',
          name: 'dashboard',
          component: DashboardView
        },
        {
          path: 'subjects/:id',
          name: 'subject-detail',
          component: SubjectDetailView
        },
        { path: 'calendar', name: 'calendar', component: CalendarView },
        { path: 'progress', name: 'progress', component: ProgressView }
      ]
    }
  ]
})

// Navigation Guard
router.beforeEach((to, from, next) => {
  const requiresAuth = to.matched.some(record => record.meta.requiresAuth);
  const user = localStorage.getItem('user');

  if (requiresAuth && !user) {
    // If route requires auth and user is not logged in, redirect to login
    next('/login');
  } else if ((to.path === '/login' || to.path === '/signup') && user) {
    // If user is logged in and tries to access login/signup, redirect to dashboard
    next('/dashboard');
  }
  else {
    // Otherwise, proceed as normal
    next();
  }
});

export default router