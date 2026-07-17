// frontend/src/components/DashboardLayout.tsx
import React from 'react';
import { Outlet, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/useAuth';

export const DashboardLayout: React.FC = () => {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  return (
    <div style={{ display: 'flex', height: '100vh', fontFamily: 'sans-serif', overflow: 'hidden' }}>
      {/* Structural Sidebar Navigation Panel */}
      <aside style={{ width: '260px', backgroundColor: '#1a202c', color: 'white', display: 'flex', flexDirection: 'column', justifyContent: 'space-between', padding: '1.5rem' }}>
        <div>
          <h3 style={{ margin: '0 0 2rem 0', color: '#63b3ed', letterSpacing: '1px' }}>TSCHEDULER Shell</h3>
          <nav style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
            <div style={{ padding: '0.75rem 1rem', backgroundColor: '#2d3748', borderRadius: '4px', cursor: 'pointer', fontWeight: 500 }}>
              📌 Main Workspace
            </div>
            <div style={{ padding: '0.75rem 1rem', color: '#a0aec0', borderRadius: '4px', cursor: 'not-allowed' }}>
              ⚙️ System Settings
            </div>
          </nav>
        </div>

        {/* User Identity Matrix and Action Nodes */}
        <div style={{ borderTop: '1px solid #4a5568', paddingTop: '1rem', display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
          <div style={{ fontSize: '0.85rem' }}>
            <div style={{ color: '#a0aec0', fontWeight: 'bold' }}>Active Session:</div>
            <div style={{ textOverflow: 'ellipsis', overflow: 'hidden', whiteSpace: 'nowrap' }} title={user?.email}>
              {user?.email}
            </div>
            <span style={{ display: 'inline-block', marginTop: '0.25rem', padding: '0.1rem 0.5rem', backgroundColor: '#4a5568', borderRadius: '12px', fontSize: '0.75rem', fontWeight: 'bold', color: '#cbd5e0' }}>
              {user?.role} Node
            </span>
          </div>
          <button 
            onClick={handleLogout}
            style={{ width: '100%', padding: '0.6rem', backgroundColor: '#e53e3e', color: 'white', border: 'none', borderRadius: '4px', fontWeight: 'bold', cursor: 'pointer', transition: 'background 0.2s' }}
          >
            Terminal Logout
          </button>
        </div>
      </aside>

      {/* Primary Workspace View Frame */}
      <main style={{ flex: 1, backgroundColor: '#f7fafc', overflowY: 'auto', display: 'flex', flexDirection: 'column' }}>
        {/* Top Status Banner */}
        <header style={{ height: '60px', backgroundColor: 'white', borderBottom: '1px solid #e2e8f0', display: 'flex', alignItems: 'center', justifyContent: 'flex-end', padding: '0 2rem' }}>
          <span style={{ color: '#4a5568', fontSize: '0.9rem', fontWeight: 500 }}>
            Operational Status: 🟢 Connected
          </span>
        </header>

        {/* Dynamic Nested Content Anchor */}
        <div style={{ padding: '2rem', flex: 1 }}>
          <Outlet />
        </div>
      </main>
    </div>
  );
};