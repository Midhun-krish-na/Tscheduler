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
   * Optional: Revokes current server session token or manages clean logout tracking.
   * The backend currently exposes login/register/refresh only, so this becomes a no-op.
   */
  logout: async (): Promise<void> => {
    try {
      await apiClient.post('/auth/logout/');
    } catch {
      // No-op: the backend does not expose a logout endpoint.
    }
  }
};