// frontend/src/types/auth.ts

export type UserRole = 'HOD' | 'FACULTY' | 'STUDENT';

export interface User {
  id: number;
  email: string;
  username: string;
  first_name: string;
  last_name: string;
  role: 'HOD' | 'FACULTY' | 'STUDENT';
  department: string | null;
  semester?: number | null;
  roll_number?: string | null;
}

export interface AuthResponse {
  access: string;
  refresh: string;
  user: User;
}

export interface AuthState {
  user: User | null;
  accessToken: string | null;
  isAuthenticated: boolean;
  loading: boolean;
}

export interface LoginCredentials {
  email: string;
  password: string;
}