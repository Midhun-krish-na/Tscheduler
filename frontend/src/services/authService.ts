// frontend/src/services/authService.ts

import apiClient from './api';
import type { LoginCredentials, AuthResponse } from '../types/auth';

export const authService = {
  /**
   * Dispatches login credentials to the Django REST endpoint
   */
  login: async (credentials: LoginCredentials): Promise<AuthResponse> => {
    const response = await apiClient.post<AuthResponse>('/auth/login/', credentials);
    return response.data;
  },

  /**
   * Optional: Revokes current server session token or manages clean logout tracking
   */
  logout: async (): Promise<void> => {
    await apiClient.post('/auth/logout/');
  }
};