// frontend/src/context/AuthContext.ts
import { createContext } from 'react';
import type { User } from '../types/auth';

export interface AuthContextType {
  user: User | null;
  token: string | null;          // 👈 Added
  isAuthenticated: boolean;      // 👈 Added
  login: (email: string, password: string) => Promise<User>;
  logout: () => void;
}

export const AuthContext = createContext<AuthContextType | undefined>(undefined);