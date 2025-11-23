import axios from 'axios';

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || 'http://localhost:8000',
});

export const analyzeUser = (username) => api.get(`/analyze/${username}`);
export const getHistory = (skip = 0, limit = 10) => api.get(`/history?skip=${skip}&limit=${limit}`);
export const healthCheck = () => api.get('/health');

export default api;
