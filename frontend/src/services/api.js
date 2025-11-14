import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const analyzeText = async (text, language = 'fr', provider = null) => {
  try {
    const response = await api.post('/analyze', { text, language, provider });
    return response.data;
  } catch (error) {
    if (error.response) {
      throw new Error(error.response.data.detail || 'Analysis failed');
    }
    throw new Error('Network error. Please check if the backend is running.');
  }
};

export const getFallacyTypes = async () => {
  try {
    const response = await api.get('/fallacies');
    return response.data.fallacies;
  } catch (error) {
    console.error('Failed to fetch fallacy types:', error);
    return [];
  }
};

export const getProviders = async () => {
  try {
    const response = await api.get('/providers');
    return response.data;
  } catch (error) {
    console.error('Failed to fetch providers:', error);
    return { providers: {}, current: 'openai' };
  }
};

export const getExamples = async () => {
  try {
    const response = await api.get('/examples');
    return response.data.examples;
  } catch (error) {
    console.error('Failed to fetch examples:', error);
    return [];
  }
};

export const checkHealth = async () => {
  try {
    const response = await api.get('/health');
    return response.data.status === 'healthy';
  } catch (error) {
    return false;
  }
};

export default api;
