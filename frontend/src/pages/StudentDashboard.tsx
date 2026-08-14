// frontend/src/pages/StudentDashboard.tsx
import React, { useEffect, useState } from 'react';
import { DashboardLayout } from '../components/DashboardLayout';
import { scheduleService } from '../services/scheduleService';
import type { ScheduleEntry } from '../types/schedule';

const DAYS = ['MON', 'TUE', 'WED', 'THU', 'FRI'] as const;
const TIME_SLOTS = ['09:00', '10:00', '11:00', '12:00', '14:00', '15:00'];

export const StudentDashboard: React.FC = () => {
  const [schedule, setSchedule] = useState<ScheduleEntry[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    scheduleService.getStudentSchedule(5, 'A')
      .then(setSchedule)
      .finally(() => setLoading(false));
  }, []);

  const getEntryForSlot = (day: string, time: string) => {
    return schedule.find(
      (item) => item.time_slot.day === day && item.time_slot.start_time.startsWith(time)
    );
  };

  return (
    <DashboardLayout title="Student Weekly Timetable">
      <div className="space-y-6">
        {/* Header Summary */}
        <div className="flex items-center justify-between rounded-2xl border border-slate-800 bg-slate-900 p-6 shadow-xl">
          <div>
            <h2 className="text-xl font-bold text-white">Semester 5 - Section A</h2>
            <p className="mt-1 text-sm text-slate-400">Weekly schedule and classroom assignments</p>
          </div>
          <span className="rounded-xl bg-blue-500/10 px-4 py-2 text-sm font-semibold text-blue-400 border border-blue-500/20">
            Active Term: Fall 2026
          </span>
        </div>

        {/* Timetable Grid View */}
        <div className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900/60 backdrop-blur-xl">
          {loading ? (
            <div className="p-12 text-center text-slate-400">Loading schedule...</div>
          ) : (
            <table className="w-full border-collapse text-left text-sm">
              <thead>
                <tr className="border-b border-slate-800 bg-slate-900/80 text-xs uppercase tracking-wider text-slate-400">
                  <th className="p-4 w-24">Time</th>
                  {DAYS.map((day) => (
                    <th key={day} className="p-4">{day}</th>
                  ))}
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-800/60">
                {TIME_SLOTS.map((time) => (
                  <tr key={time} className="hover:bg-slate-800/30 transition-colors">
                    <td className="p-4 font-mono text-xs font-semibold text-slate-400 bg-slate-900/40">
                      {time}
                    </td>
                    {DAYS.map((day) => {
                      const entry = getEntryForSlot(day, time);
                      return (
                        <td key={`${day}-${time}`} className="p-2 min-w-[160px]">
                          {entry ? (
                            <div className="rounded-xl border border-blue-500/30 bg-blue-600/10 p-3 shadow-sm hover:border-blue-500/60 transition-all">
                              <p className="font-bold text-white text-xs">{entry.subject.code}</p>
                              <p className="text-xs text-slate-300 truncate">{entry.subject.name}</p>
                              <div className="mt-2 flex items-center justify-between text-[11px] text-slate-400">
                                <span>📍 {entry.classroom.room_number}</span>
                                <span>👨‍🏫 {entry.faculty_name.split(' ')[1]}</span>
                              </div>
                            </div>
                          ) : (
                            <div className="h-16 rounded-xl border border-dashed border-slate-800/80 bg-slate-950/20 flex items-center justify-center text-xs text-slate-600">
                              Free
                            </div>
                          )}
                        </td>
                      );
                    })}
                  </tr>
                ))}
              </tbody>
            </table>
          )}
        </div>
      </div>
    </DashboardLayout>
  );
};