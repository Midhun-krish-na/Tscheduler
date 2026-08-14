// frontend/src/context/AuthProvider.tsx
import React, { useState } from 'react';
import type { User } from '../types/auth';
import { authService } from '../services/authService';
import { AuthContext } from './AuthContext';



export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  // 1. Initialize user state from localStorage with safe parsing
  const [user, setUser] = useState<User | null>(() => {
    const savedUser = localStorage.getItem('user');
    if (savedUser) {
      try {
        return JSON.parse(savedUser) as User;
      } catch (error) {
        console.error('Failed to parse saved user session:', error);
        localStorage.removeItem('user');
        localStorage.removeItem('token');
      }
    }
    return null;
  });

  // 2. Initialize token state from localStorage
  const [token, setToken] = useState<string | null>(() => {
    return localStorage.getItem('token');
  });

  // 3. Derived authentication status
  const isAuthenticated = Boolean(token && user);

  // 4. Login action handler
  const login = async (email: string, password: string): Promise<User> => {
    const response = await authService.login({ email, password });
    const userData: User = response.user;
    const newToken: string = response.access;

    // Persist session to local storage
    localStorage.setItem('token', newToken);
    localStorage.setItem('user', JSON.stringify(userData));

    // Update React state
    setToken(newToken);
    setUser(userData);

    return userData;
  };

  // 5. Logout action handler
  const logout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    setToken(null);
    setUser(null);
  };

  return (
    <AuthContext.Provider value={{ user, token, isAuthenticated, login, logout }}>
      {children}
    </AuthContext.Provider>
  );
};