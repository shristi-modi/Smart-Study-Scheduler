// src/stores/auth.js
import { defineStore } from 'pinia';
import apiClient from '@/services/api';

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: JSON.parse(localStorage.getItem('user')),
    subjects: [],
    revisions: [],
    progress: [],
    currentSubject: null,
  }),
  actions: {
    // ... all other actions like login, logout, etc. remain the same ...
    async login(username, password) {
      const formData = new URLSearchParams();
      formData.append('username', username);
      formData.append('password', password);
      try {
        const response = await apiClient.post('/auth/token', formData, {
          headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        });
        this.user = response.data;
        localStorage.setItem('user', JSON.stringify(this.user));
        return true;
      } catch (error) { console.error('Login failed:', error); throw error; }
    },
    logout() {
      this.user = null; this.subjects = []; this.revisions = []; this.progress = []; this.currentSubject = null;
      localStorage.removeItem('user');
    },
    async signup(username, email, password) {
      try {
        await apiClient.post('/users/', { username, email, password });
        return true;
      } catch (error) { console.error('The signup action failed:', error); throw error; }
    },

    // --- DEBUGGING LOGS ADDED HERE ---
    async fetchSubjects() {
      if (!this.user) return;
      try {
        console.log('STORE: Starting fetchSubjects...');
        const response = await apiClient.get(`/users/${this.user.id}/subjects/`);
        console.log('STORE: API returned new subjects:', response.data);
        this.subjects = response.data;
        console.log('STORE: State updated. Current subjects:', this.subjects);
      } catch (error) {
        console.error('STORE: Failed to fetch subjects:', error);
      }
    },
    async addSubject(subjectName) {
      if (!this.user) return;
      try {
        console.log('STORE: Starting addSubject with name:', subjectName);
        await apiClient.post(`/users/${this.user.id}/subjects/`, { name: subjectName });
        console.log('STORE: POST request successful. Now fetching updated list...');
        await this.fetchSubjects();
      } catch (error) {
        console.error('STORE: Failed to add subject:', error);
      }
    },
    // --- END OF DEBUGGING SECTION ---

    async fetchRevisions() {
      if (!this.user) return;
      try {
        const response = await apiClient.get(`/users/${this.user.id}/revisions/`);
        this.revisions = response.data;
      } catch (error) { console.error('Failed to fetch revisions:', error); }
    },
    async fetchProgress() {
      if (!this.user) return;
      try {
        const response = await apiClient.get(`/users/${this.user.id}/progress/`);
        this.progress = response.data;
      } catch (error) { console.error('Failed to fetch progress:', error); }
    },
    async fetchSubjectDetails(subjectId) {
      if (!this.user) return;
      try {
        const response = await apiClient.get(`/subjects/${subjectId}`);
        this.currentSubject = response.data;
      } catch (error) {
        console.error('Failed to get subject details:', error);
        this.currentSubject = null;
      }
    },
    async updateSubject(subjectId, subjectName) {
      if (!this.user) return;
      try {
        await apiClient.put(`/subjects/${subjectId}`, { name: subjectName });
        await this.fetchSubjects();
      } catch (error) { console.error('Failed to update subject:', error); }
    },
    async deleteSubject(subjectId) {
      if (!this.user) return;
      try {
        await apiClient.delete(`/subjects/${subjectId}`);
        await this.fetchSubjects();
      } catch (error) { console.error('Failed to delete subject:', error); }
    },
    async logStudySession(subjectId, topics) {
      if (!this.user) return;
      try {
        const sessionData = { start_time: new Date().toISOString(), topics_covered: topics };
        await apiClient.post(`/subjects/${subjectId}/sessions/`, sessionData);
        await this.fetchSubjectDetails(subjectId);
        return true;
      } catch (error) { console.error('Failed to log session:', error); throw error; }
    },
    async updateStudySession(sessionId, topics) {
        if (!this.user || !this.currentSubject) return;
        try {
          const sessionData = {
            start_time: new Date().toISOString(),
            topics_covered: topics
          };
          await apiClient.put(`/sessions/${sessionId}`, sessionData);
          await this.fetchSubjectDetails(this.currentSubject.id);
        } catch (error) {
          console.error('Failed to update session:', error);
        }
    },
    async deleteStudySession(sessionId) {
        if (!this.user || !this.currentSubject) return;
        try {
          await apiClient.delete(`/sessions/${sessionId}`);
          await this.fetchSubjectDetails(this.currentSubject.id);
        } catch (error) {
          console.error('Failed to delete session:', error);
        }
    },
    async completeStudySession(sessionId) {
      if (!this.user) return;
      try {
        await apiClient.put(`/sessions/${sessionId}/complete`);
        if (this.currentSubject) {
          await this.fetchSubjectDetails(this.currentSubject.id);
        }
      } catch (error) {
        console.error('Failed to complete session:', error);
      }
    },
    async rateRevision(revisionId, rating) {
      if (!this.user) return;
      try {
        await apiClient.put(`/revisions/${revisionId}/rate`, { recall_rating: rating });
        await this.fetchRevisions();
        await this.fetchSubjects();
      } catch (error) {
        console.error('Failed to rate revision:', error);
      }
    }
  },
});