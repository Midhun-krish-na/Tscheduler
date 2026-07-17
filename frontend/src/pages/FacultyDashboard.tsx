import React from 'react';

export const FacultyDashboard: React.FC = () => {
  return (
    <div>
      <h2 style={{ margin: '0 0 0.5rem 0', color: '#2d3748' }}>Faculty Portal</h2>
      <p style={{ color: '#718096', margin: '0 0 2rem 0' }}>Review your weekly assigned lecture grids and submit operational time-slot preferences.</p>
      
      <div style={{ padding: '1.5rem', backgroundColor: 'white', borderRadius: '8px', border: '1px solid #e2e8f0', marginBottom: '1.5rem' }}>
        <h4 style={{ margin: '0 0 1rem 0' }}>⏳ My Schedule Grid</h4>
        <div style={{ padding: '2rem', textAlign: 'center', color: '#a0aec0', border: '2px dashed #e2e8f0', borderRadius: '6px' }}>
          No active timetable published by HOD yet.
        </div>
      </div>
    </div>
  );
};