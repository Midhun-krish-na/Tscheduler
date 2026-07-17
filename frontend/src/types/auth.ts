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
// Append to the bottom of frontend/src/types/auth.ts

export interface LoginCredentials {
  email: string;
  // Using standard string field maps for passwords
  password: string;
}

export interface AuthResponse {
  access: string;
  refresh: string;
  user: User; // Reuses the User definition we built earlier
}