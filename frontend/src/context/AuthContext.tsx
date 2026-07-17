// frontend/src/context/AuthContext.ts
import { createContext } from 'react';
import type { User } from '../types/auth';

export interface AuthContextType {
  user: User | null;
  accessToken: string | null;
  isAuthenticated: boolean;
  login: (token: string, userData: User) => void;
  logout: () => void;
}

// This file now ONLY exports the core context object configuration
export const AuthContext = createContext<AuthContextType | undefined>(undefined);