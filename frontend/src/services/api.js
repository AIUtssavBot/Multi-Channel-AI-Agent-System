// ============================================================================
// src/services/api.js - API Service
// ============================================================================

import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json'
  }
});

export const processVoice = async (text) => {
  try {
    const response = await api.post('/api/voice', { text });
    return response.data;
  } catch (error) {
    console.error('API Error:', error);
    throw error;
  }
};

export const uploadFile = async (file) => {
  const formData = new FormData();
  formData.append('file', file);
  
  try {
    const response = await api.post('/api/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    });
    return response.data;
  } catch (error) {
    console.error('Upload Error:', error);
    throw error;
  }
};

export const getAgentStatus = async () => {
  try {
    const response = await api.get('/api/agents/status');
    return response.data;
  } catch (error) {
    console.error('Status Error:', error);
    throw error;
  }
};

export default api;