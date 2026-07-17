import React from 'react';

export const StudentDashboard: React.FC = () => {
  return (
    <div>
      <h2 style={{ margin: '0 0 0.5rem 0', color: '#2d3748' }}>Student Timetable Portal</h2>
      <p style={{ color: '#718096', margin: '0 0 2rem 0' }}>Access your personalized batch schedule and track daily room assignments.</p>
      
      <div style={{ padding: '1.5rem', backgroundColor: 'white', borderRadius: '8px', border: '1px solid #e2e8f0' }}>
        <h4 style={{ margin: '0 0 1rem 0' }}>📖 Today's Agenda</h4>
        <p style={{ fontSize: '0.875rem', color: '#718096' }}>Select your academic batch to pull calendar listings.</p>
      </div>
    </div>
  );
};