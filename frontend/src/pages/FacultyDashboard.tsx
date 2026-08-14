// frontend/src/pages/FacultyDashboard.tsx
import React, { useEffect, useState } from 'react';
import { DashboardLayout } from '../components/DashboardLayout';
import { scheduleService } from '../services/scheduleService';
import type { ScheduleEntry } from '../types/schedule';

export const FacultyDashboard: React.FC = () => {
  const [classes, setClasses] = useState<ScheduleEntry[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    scheduleService.getFacultySchedule()
      .then(setClasses)
      .finally(() => setLoading(false));
  }, []);

  return (
    <DashboardLayout title="Faculty Schedule & Portal">
      <div className="space-y-6">
        {/* Header Summary */}
        <div className="grid grid-cols-1 gap-4 md:grid-cols-3">
          <div className="rounded-2xl border border-slate-800 bg-slate-900/80 p-5 shadow-xl">
            <p className="text-xs font-semibold text-slate-400">Assigned Courses</p>
            <p className="mt-2 text-3xl font-bold text-blue-400">{classes.length}</p>
          </div>
          <div className="rounded-2xl border border-slate-800 bg-slate-900/80 p-5 shadow-xl">
            <p className="text-xs font-semibold text-slate-400">Weekly Contact Hours</p>
            <p className="mt-2 text-3xl font-bold text-indigo-400">14 hrs</p>
          </div>
          <div className="rounded-2xl border border-slate-800 bg-slate-900/80 p-5 shadow-xl">
            <p className="text-xs font-semibold text-slate-400">Upcoming Lecture</p>
            <p className="mt-2 text-base font-bold text-emerald-400">CS301 (LH-101)</p>
          </div>
        </div>

        {/* Schedule List */}
        <div className="rounded-2xl border border-slate-800 bg-slate-900/60 p-6 shadow-xl backdrop-blur-xl">
          <h2 className="text-lg font-bold text-white mb-4">My Assigned Classes</h2>
          
          {loading ? (
            <p className="text-sm text-slate-400">Loading schedule...</p>
          ) : (
            <div className="space-y-3">
              {classes.map((item) => (
                <div
                  key={item.id}
                  className="flex flex-col sm:flex-row sm:items-center justify-between rounded-xl border border-slate-800 bg-slate-900/80 p-4 hover:border-slate-700 transition-all gap-4"
                >
                  <div className="space-y-1">
                    <div className="flex items-center space-x-2">
                      <span className="rounded-md bg-blue-500/10 px-2.5 py-0.5 text-xs font-semibold text-blue-400 border border-blue-500/20">
                        {item.subject.code}
                      </span>
                      <h3 className="font-semibold text-white text-sm">{item.subject.name}</h3>
                    </div>
                    <p className="text-xs text-slate-400">
                      Semester {item.semester} • Section {item.section}
                    </p>
                  </div>

                  <div className="flex items-center space-x-6 text-xs text-slate-300">
                    <span className="flex items-center gap-1.5 font-mono">
                      🕒 {item.time_slot.day} {item.time_slot.start_time} - {item.time_slot.end_time}
                    </span>
                    <span className="flex items-center gap-1.5 font-semibold text-indigo-400">
                      📍 {item.classroom.room_number}
                    </span>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </DashboardLayout>
  );
};