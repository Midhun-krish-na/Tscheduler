// frontend/src/pages/Unauthorized.tsx
import React from 'react';

export const Unauthorized: React.FC = () => {
  return (
    <div style={{ padding: '2rem', textAlign: 'center', fontFamily: 'sans-serif', marginTop: '10%' }}>
      <h1 style={{ color: '#dc3545' }}>403 - Access Denied</h1>
      <p style={{ color: '#666' }}>Your assigned role lacks the authorization protocols required for this module.</p>
    </div>
  );
};