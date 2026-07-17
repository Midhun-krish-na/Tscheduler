// frontend/src/App.tsx
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider } from './context/AuthProvider';
import { ProtectedRoute } from './components/ProtectedRoute';
import { DashboardLayout } from './components/DashboardLayout'; // New Shell Layer
import { Login } from './pages/Login';
import { HODDashboard } from './pages/HODDashboard';
import { FacultyDashboard } from './pages/FacultyDashboard';
import { StudentDashboard } from './pages/StudentDashboard';
import { Unauthorized } from './pages/Unauthorized';

export default function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <Routes>
          {/* Public Target Channels */}
          <Route path="/login" element={<Login />} />
          <Route path="/unauthorized" element={<Unauthorized />} />

          {/* Secure System Shell Layer Wrapper */}
          <Route element={<DashboardLayout />}>
            {/* Secure Head of Department (HOD) Framework */}
            <Route element={<ProtectedRoute allowedRoles={['HOD']} />}>
              <Route path="/hod/dashboard" element={<HODDashboard />} />
            </Route>

            {/* Secure Academic Faculty Bounds */}
            <Route element={<ProtectedRoute allowedRoles={['FACULTY']} />}>
              <Route path="/faculty/dashboard" element={<FacultyDashboard />} />
            </Route>

            {/* Secure Student Portal Bounds */}
            <Route element={<ProtectedRoute allowedRoles={['STUDENT']} />}>
              <Route path="/student/dashboard" element={<StudentDashboard />} />
            </Route>
          </Route>

          {/* Root Catchment Fallback */}
          <Route path="*" element={<Navigate to="/login" replace />} />
        </Routes>
      </BrowserRouter>
    </AuthProvider>
  );
}