// frontend/src/components/DashboardLayout.tsx
import React, { useState } from 'react';
import { useAuth } from '../context/useAuth';
import { useNavigate } from 'react-router-dom';

interface DashboardLayoutProps {
  children: React.ReactNode;
  title?: string;
}

export const DashboardLayout: React.FC<DashboardLayoutProps> = ({ children, title = 'Dashboard' }) => {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const [isMobileSidebarOpen, setIsMobileSidebarOpen] = useState(false);

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  return (
    <div className="flex h-screen overflow-hidden bg-slate-950 text-slate-100">
      {/* Mobile Sidebar Overlay */}
      {isMobileSidebarOpen && (
        <div
          className="fixed inset-0 z-40 bg-slate-950/80 backdrop-blur-sm lg:hidden"
          onClick={() => setIsMobileSidebarOpen(false)}
        />
      )}

      {/* Sidebar Navigation */}
      <aside
        className={`fixed inset-y-0 left-0 z-50 flex w-64 flex-col border-r border-slate-800 bg-slate-900 transition-transform duration-300 ease-in-out lg:static lg:translate-x-0 ${
          isMobileSidebarOpen ? 'translate-x-0' : '-translate-x-full'
        }`}
      >
        {/* Brand */}
        <div className="flex h-16 items-center border-b border-slate-800 px-6">
          <div className="flex items-center gap-3">
            <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-blue-600 font-bold text-white">
              Ts
            </div>
            <span className="text-lg font-bold text-white">Tscheduler</span>
          </div>
        </div>

        {/* User Role Badge */}
        <div className="m-4 rounded-xl border border-slate-800 bg-slate-950/50 p-3">
          <p className="text-xs font-semibold text-slate-400">Logged in as</p>
          <p className="text-sm font-semibold text-white">{user?.first_name || user?.username || 'User'}</p>
          <span className="mt-1 inline-block rounded-md bg-blue-500/10 px-2 py-0.5 text-xs font-medium text-blue-400">
            {user?.role || 'STUDENT'}
          </span>
        </div>

        {/* Nav Links */}
        <nav className="flex-1 space-y-1 px-4 py-2">
          <a
            href="#"
            className="flex items-center gap-3 rounded-xl bg-blue-600/10 px-4 py-3 text-sm font-medium text-blue-400 transition-colors"
          >
            <span>📊</span> Dashboard
          </a>
          <a
            href="#"
            className="flex items-center gap-3 rounded-xl px-4 py-3 text-sm font-medium text-slate-400 transition-colors hover:bg-slate-800/60 hover:text-slate-200"
          >
            <span>📅</span> Schedule
          </a>
          <a
            href="#"
            className="flex items-center gap-3 rounded-xl px-4 py-3 text-sm font-medium text-slate-400 transition-colors hover:bg-slate-800/60 hover:text-slate-200"
          >
            <span>🏫</span> Department
          </a>
        </nav>

        {/* Footer Actions */}
        <div className="border-t border-slate-800 p-4">
          <button
            onClick={handleLogout}
            className="flex w-full items-center justify-center gap-2 rounded-xl border border-slate-800 bg-slate-900 px-4 py-2.5 text-sm font-medium text-slate-300 transition-colors hover:border-slate-700 hover:bg-slate-800 hover:text-white"
          >
            <span>🚪</span> Sign Out
          </button>
        </div>
      </aside>

      {/* Main Viewport */}
      <div className="flex flex-1 flex-col overflow-hidden">
        {/* Top Navbar */}
        <header className="flex h-16 items-center justify-between border-b border-slate-800 bg-slate-900/50 px-6 backdrop-blur-md">
          <div className="flex items-center gap-4">
            <button
              onClick={() => setIsMobileSidebarOpen(!isMobileSidebarOpen)}
              className="rounded-lg p-2 text-slate-400 hover:bg-slate-800 hover:text-white lg:hidden"
            >
              ☰
            </button>
            <h1 className="text-xl font-bold text-white">{title}</h1>
          </div>

          <div className="flex items-center gap-3">
            {user?.department && (
              <span className="hidden rounded-lg bg-slate-800 px-3 py-1.5 text-xs font-semibold text-slate-300 sm:inline-block">
                Dept: {user.department}
              </span>
            )}
          </div>
        </header>

        {/* Scrollable Main Content Zone */}
        <main className="flex-1 overflow-y-auto bg-slate-950 p-6">
          {children}
        </main>
      </div>
    </div>
  );
};