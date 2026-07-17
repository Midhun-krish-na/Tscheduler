// frontend/src/services/api.ts

import axios, { type AxiosInstance, type InternalAxiosRequestConfig } from 'axios';

// 1. Pull the base URL from environment variables, falling back to localhost if missing
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1';

const apiClient: AxiosInstance = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 10000, // Drop the request if backend takes longer than 10 seconds to respond
});

// 2. Request Interceptor: Automatically inject JWT tokens into headers
apiClient.interceptors.request.use(
  (config: InternalAxiosRequestConfig) => {
    const token = localStorage.getItem('accessToken');
    
    // If a token is found in storage, attach it as a Bearer token
    if (token && config.headers) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    
    return config;
  },
  (error) => {
    // Handle request errors right before they leave the client
    return Promise.reject(error);
  }
);

// 3. Response Interceptor: Catch global server errors (like expired tokens)
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    // If the server responds with 401 Unauthorized, the user's token likely expired
    if (error.response && error.response.status === 401) {
      console.warn('Session expired or unauthorized token detected. Logging out...');
      localStorage.removeItem('accessToken');
      localStorage.removeItem('user');
      
      // Force a redirect back to login if necessary
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

export default apiClient;