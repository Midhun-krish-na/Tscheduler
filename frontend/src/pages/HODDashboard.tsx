// frontend/src/pages/HODDashboard.tsx
import React, { useState } from 'react';
import { DashboardLayout } from '../components/DashboardLayout';

export const HODDashboard: React.FC = () => {
  const [subject, setSubject] = useState('');
  const [faculty, setFaculty] = useState('');
  const [room, setRoom] = useState('');

  const handleAllocate = (e: React.FormEvent) => {
    e.preventDefault();
    alert(`Allocated ${subject} to ${faculty} in room ${room}!`);
  };

  return (
    <DashboardLayout title="HOD Management Portal">
      <div className="space-y-6">
        {/* Quick Stats */}
        <div className="grid grid-cols-1 gap-4 sm:grid-cols-3">
          <div className="rounded-2xl border border-slate-800 bg-slate-900 p-5">
            <p className="text-xs font-semibold text-slate-400">Department Faculty</p>
            <p className="mt-1 text-2xl font-bold text-white">18</p>
          </div>
          <div className="rounded-2xl border border-slate-800 bg-slate-900 p-5">
            <p className="text-xs font-semibold text-slate-400">Active Subjects</p>
            <p className="mt-1 text-2xl font-bold text-white">32</p>
          </div>
          <div className="rounded-2xl border border-slate-800 bg-slate-900 p-5">
            <p className="text-xs font-semibold text-slate-400">Conflict Alerts</p>
            <p className="mt-1 text-2xl font-bold text-emerald-400">0 Conflicts</p>
          </div>
        </div>

        {/* Timetable Slot Allocator Form */}
        <div className="rounded-2xl border border-slate-800 bg-slate-900/80 p-6 shadow-xl backdrop-blur-xl">
          <h2 className="text-lg font-bold text-white mb-1">Manual Schedule Allocation</h2>
          <p className="text-xs text-slate-400 mb-6">Assign faculty members and classrooms to subject time slots.</p>

          <form onSubmit={handleAllocate} className="grid grid-cols-1 gap-4 sm:grid-cols-3">
            <div>
              <label className="block text-xs font-semibold text-slate-300 mb-1.5">Subject</label>
              <input
                type="text"
                placeholder="e.g. CS301 - DBMS"
                value={subject}
                onChange={(e) => setSubject(e.target.value)}
                className="w-full rounded-xl border border-slate-800 bg-slate-950 px-3 py-2 text-sm text-white placeholder-slate-600 focus:border-blue-500 focus:outline-none"
              />
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-300 mb-1.5">Faculty Member</label>
              <input
                type="text"
                placeholder="e.g. Dr. Alan Turing"
                value={faculty}
                onChange={(e) => setFaculty(e.target.value)}
                className="w-full rounded-xl border border-slate-800 bg-slate-950 px-3 py-2 text-sm text-white placeholder-slate-600 focus:border-blue-500 focus:outline-none"
              />
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-300 mb-1.5">Classroom</label>
              <input
                type="text"
                placeholder="e.g. LH-101"
                value={room}
                onChange={(e) => setRoom(e.target.value)}
                className="w-full rounded-xl border border-slate-800 bg-slate-950 px-3 py-2 text-sm text-white placeholder-slate-600 focus:border-blue-500 focus:outline-none"
              />
            </div>

            <div className="sm:col-span-3 flex justify-end mt-2">
              <button
                type="submit"
                className="rounded-xl bg-blue-600 px-6 py-2.5 text-xs font-semibold text-white shadow-lg transition-all hover:bg-blue-500"
              >
                Assign Slot
              </button>
            </div>
          </form>
        </div>
      </div>
    </DashboardLayout>
  );
};