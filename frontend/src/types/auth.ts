// frontend/src/types/auth.ts

export type UserRole = 'HOD' | 'FACULTY' | 'STUDENT';

export interface User {
  id: number;
  email: string;
  username: string;
  role: UserRole;
}

export interface AuthState {
  user: User | null;
  accessToken: string | null;
  isAuthenticated: boolean;
  loading: boolean;
}