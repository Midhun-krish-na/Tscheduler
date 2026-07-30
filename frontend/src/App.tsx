// frontend/src/App.tsx
import React from 'react';
import { BrowserRouter, Routes, Route, Navigate, Link } from 'react-router-dom';
import { Login } from './pages/Login';
import { ProtectedRoute } from './components/ProtectedRoute';
import { DashboardLayout } from './components/DashboardLayout';

// Placeholder Pages (Replace these with your actual page components later)
const HODDashboard: React.FC = () => (
  <DashboardLayout title="HOD Management Portal">
    <div className="space-y-6">
      <div className="rounded-2xl border border-slate-800 bg-slate-900 p-6 shadow-xl">
        <h2 className="text-xl font-bold text-white">Department Overview</h2>
        <p className="mt-2 text-sm text-slate-400">
          Manage schedules, resolve timetable conflicts, and allocate department resources.
        </p>
      </div>
      <div className="grid grid-cols-1 gap-4 md:grid-cols-3">
        <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-4">
          <p className="text-xs font-semibold text-slate-400">Total Courses</p>
          <p className="text-2xl font-bold text-blue-400">24</p>
        </div>
        <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-4">
          <p className="text-xs font-semibold text-slate-400">Active Faculty</p>
          <p className="text-2xl font-bold text-indigo-400">12</p>
        </div>
        <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-4">
          <p className="text-xs font-semibold text-slate-400">Schedule Conflicts</p>
          <p className="text-2xl font-bold text-emerald-400">0</p>
        </div>
      </div>
    </div>
  </DashboardLayout>
);

const FacultyDashboard: React.FC = () => (
  <DashboardLayout title="Faculty Schedule & Portal">
    <div className="rounded-2xl border border-slate-800 bg-slate-900 p-6 shadow-xl">
      <h2 className="text-xl font-bold text-white">Teaching Schedule</h2>
      <p className="mt-2 text-sm text-slate-400">
        View your assigned classes, lab sessions, and office hours.
      </p>
    </div>
  </DashboardLayout>
);

const StudentDashboard: React.FC = () => (
  <DashboardLayout title="Student Weekly Timetable">
    <div className="rounded-2xl border border-slate-800 bg-slate-900 p-6 shadow-xl">
      <h2 className="text-xl font-bold text-white">My Classes</h2>
      <p className="mt-2 text-sm text-slate-400">
        View your weekly course schedule and upcoming classroom assignments.
      </p>
    </div>
  </DashboardLayout>
);

const UnauthorizedPage: React.FC = () => (
  <div className="flex min-h-screen items-center justify-center bg-slate-950 p-6 text-center">
    <div className="max-w-md rounded-2xl border border-slate-800 bg-slate-900 p-8 shadow-2xl">
      <div className="mx-auto flex h-16 w-16 items-center justify-center rounded-full bg-red-500/10 text-2xl text-red-500">
        🚫
      </div>
      <h1 className="mt-4 text-2xl font-bold text-white">403 - Access Denied</h1>
      <p className="mt-2 text-sm text-slate-400">
        You do not have permission to access this page with your current account role.
      </p>
      <Link
        to="/login"
        className="mt-6 inline-block rounded-xl bg-blue-600 px-6 py-2.5 text-sm font-semibold text-white shadow-lg transition-all hover:bg-blue-500"
      >
        Return to Login
      </Link>
    </div>
  </div>
);

export function App() {
  return (
    <BrowserRouter>
      <Routes>
        {/* Public Route */}
        <Route path="/login" element={<Login />} />
        <Route path="/unauthorized" element={<UnauthorizedPage />} />

        {/* Protected HOD Routes */}
        <Route element={<ProtectedRoute allowedRoles={['HOD']} />}>
          <Route path="/hod/dashboard" element={<HODDashboard />} />
        </Route>

        {/* Protected Faculty Routes */}
        <Route element={<ProtectedRoute allowedRoles={['FACULTY']} />}>
          <Route path="/faculty/dashboard" element={<FacultyDashboard />} />
        </Route>

        {/* Protected Student Routes */}
        <Route element={<ProtectedRoute allowedRoles={['STUDENT']} />}>
          <Route path="/student/dashboard" element={<StudentDashboard />} />
        </Route>

        {/* Fallback Redirect */}
        <Route path="*" element={<Navigate to="/login" replace />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;