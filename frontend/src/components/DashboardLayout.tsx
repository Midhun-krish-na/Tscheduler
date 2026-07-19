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
    <div className="flex h-screen overflow-hidden bg-slate-50 font-sans">
      {/* Sidebar Navigation */}
      <aside className="flex w-64 flex-col justify-between bg-slate-900 p-6 text-white shadow-xl">
        <div className="space-y-6">
          <div className="flex items-center gap-2 border-b border-slate-800 pb-4">
            <span className="text-2xl">🗓️</span>
            <span className="text-xl font-bold tracking-wider text-blue-400">TSCHEDULER</span>
          </div>
          
          <nav className="space-y-2">
            <div className="flex items-center gap-3 rounded-lg bg-slate-800 px-4 py-3 text-sm font-semibold text-blue-400 transition-colors cursor-pointer">
              <span>📌</span>
              <span>Main Workspace</span>
            </div>
            <div className="flex items-center gap-3 rounded-lg px-4 py-3 text-sm font-medium text-slate-400 transition-colors cursor-not-allowed hover:bg-slate-800/30 hover:text-slate-300">
              <span>⚙️</span>
              <span>System Settings</span>
            </div>
          </nav>
        </div>

        {/* Identity & Action Hub */}
        <div className="border-t border-slate-800 pt-6 space-y-4">
          <div className="rounded-xl bg-slate-800/50 p-4 space-y-2">
            <span className="text-xs uppercase tracking-wider text-slate-500 font-bold block">
              Session Active
            </span>
            <p className="truncate text-sm font-medium text-slate-200" title={user?.email}>
              {user?.email}
            </p>
            <span className="inline-flex items-center rounded-full bg-blue-900/40 px-2.5 py-0.5 text-xs font-semibold text-blue-300 ring-1 ring-inset ring-blue-400/30">
              {user?.role}
            </span>
          </div>

          <button 
            onClick={handleLogout}
            className="w-full rounded-lg bg-red-600/95 py-2.5 text-sm font-semibold text-white shadow-md shadow-red-900/20 transition-all hover:bg-red-700 hover:shadow-lg"
          >
            Terminal Logout
          </button>
        </div>
      </aside>

      {/* Primary Content View Frame */}
      <main className="flex flex-1 flex-col overflow-y-auto">
        {/* Top Header */}
        <header className="flex h-16 items-center justify-end border-b border-slate-200 bg-white px-8 shadow-sm shadow-slate-100/40">
          <span className="inline-flex items-center gap-1.5 text-sm font-semibold text-emerald-600 bg-emerald-50 px-3 py-1 rounded-full">
            <span className="h-2 w-2 rounded-full bg-emerald-500 animate-pulse" />
            System Status: Connected
          </span>
        </header>

        {/* Nested Content Container */}
        <div className="flex-1 p-8">
          <div className="h-full rounded-2xl border border-slate-100 bg-white p-6 shadow-sm">
            <Outlet />
          </div>
        </div>
      </main>
    </div>
  );
};