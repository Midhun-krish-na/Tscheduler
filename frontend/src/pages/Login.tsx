// frontend/src/pages/Login.tsx
import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../context/useAuth';
import { authService } from '../services/authService';
import { AxiosError } from 'axios';

export const Login: React.FC = () => {
  const { login } = useAuth();
  const navigate = useNavigate();

  // 1. Local state management for form values and runtime status
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState<string | null>(null);
  const [isLoading, setIsLoading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setIsLoading(true);

    try {
      // 2. Fire the credentials to your partner's backend API client
      const response = await authService.login({ email, password });
      
      // 3. Save the token and user payload into global Auth State (and localStorage)
      login(response.access, response.user);

      // 4. Role-Based Routing: Dynamically funnel users to their authorized workspace
      const userRole = response.user.role;
      if (userRole === 'HOD') {
        navigate('/hod/dashboard');
      } else if (userRole === 'FACULTY') {
        navigate('/faculty/dashboard');
      } else if (userRole === 'STUDENT') {
        navigate('/student/dashboard');
      } else {
        navigate('/unauthorized');
      }
    }  catch (err) {
      // Cast the error safely using Axios check utilities
      const axiosError = err as AxiosError<{ detail?: string; message?: string }>;
      
      console.error('Authentication gate error:', axiosError);
      
      // Extract the server error string safely with optional chaining
      const serverMessage = axiosError.response?.data?.detail || axiosError.response?.data?.message;
      setError(serverMessage || 'Invalid email credentials or password. Please try again.');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '100vh', fontFamily: 'sans-serif', backgroundColor: '#f5f5f5' }}>
      <form onSubmit={handleSubmit} style={{ padding: '2rem', backgroundColor: 'white', border: '1px solid #e0e0e0', borderRadius: '8px', width: '340px', display: 'flex', flexDirection: 'column', gap: '1.2rem', boxShadow: '0 4px 6px rgba(0,0,0,0.05)' }}>
        <div style={{ textAlign: 'center', marginBottom: '0.5rem' }}>
          <h2 style={{ margin: '0 0 0.5rem 0', color: '#333' }}>Tscheduler Login</h2>
          <p style={{ margin: 0, fontSize: '0.875rem', color: '#666' }}>Academic Management System</p>
        </div>
        
        {/* Error Alert Bar */}
        {error && (
          <div style={{ padding: '0.75rem', backgroundColor: '#fff5f5', color: '#e53e3e', border: '1px solid #fed7d7', borderRadius: '4px', fontSize: '0.875rem' }}>
            {error}
          </div>
        )}

        <div style={{ display: 'flex', flexDirection: 'column', gap: '0.4rem' }}>
          <label style={{ fontSize: '0.875rem', fontWeight: 600, color: '#4a5568' }}>Email Address</label>
          <input 
            type="email" 
            value={email} 
            onChange={(e) => setEmail(e.target.value)} 
            required 
            disabled={isLoading}
            placeholder="name@institution.edu"
            style={{ padding: '0.6rem', borderRadius: '4px', border: '1px solid #cbd5e0', fontSize: '1rem', outline: 'none' }} 
          />
        </div>

        <div style={{ display: 'flex', flexDirection: 'column', gap: '0.4rem' }}>
          <label style={{ fontSize: '0.875rem', fontWeight: 600, color: '#4a5568' }}>Password</label>
          <input 
            type="password" 
            value={password} 
            onChange={(e) => setPassword(e.target.value)} 
            required 
            disabled={isLoading}
            placeholder="••••••••"
            style={{ padding: '0.6rem', borderRadius: '4px', border: '1px solid #cbd5e0', fontSize: '1rem', outline: 'none' }} 
          />
        </div>

        <button 
          type="submit" 
          disabled={isLoading}
          style={{ padding: '0.75rem', backgroundColor: isLoading ? '#a0aec0' : '#3182ce', color: 'white', border: 'none', borderRadius: '4px', cursor: isLoading ? 'not-allowed' : 'pointer', fontWeight: 'bold', fontSize: '1rem', marginTop: '0.5rem', transition: 'background-color 0.2s' }}
        >
          {isLoading ? 'Verifying Session...' : 'Sign In'}
        </button>
      </form>
    </div>
  );
};