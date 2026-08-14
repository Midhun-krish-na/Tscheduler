// frontend/src/services/scheduleService.ts
import apiClient from './api';
import type { ScheduleEntry } from '../types/schedule';

// Toggle this flag when your partner's backend endpoints are ready!
const USE_MOCK_DATA = false;

const MOCK_SCHEDULE: ScheduleEntry[] = [
  {
    id: 1,
    subject: { id: 101, code: 'CS301', name: 'Database Management Systems', credits: 4, semester: 5 },
    faculty_name: 'Dr. Alan Turing',
    classroom: { id: 1, room_number: 'LH-101', capacity: 60, room_type: 'LECTURE' },
    time_slot: { id: 1, day: 'MON', start_time: '09:00', end_time: '10:00' },
    semester: 5,
    section: 'A',
  },
  {
    id: 2,
    subject: { id: 102, code: 'CS302', name: 'Operating Systems Lab', credits: 2, semester: 5 },
    faculty_name: 'Prof. Grace Hopper',
    classroom: { id: 2, room_number: 'LAB-02', capacity: 30, room_type: 'LAB' },
    time_slot: { id: 2, day: 'MON', start_time: '10:00', end_time: '12:00' },
    semester: 5,
    section: 'A',
  },
];

export const scheduleService = {
  getStudentSchedule: async (semester: number, section: string): Promise<ScheduleEntry[]> => {
    if (USE_MOCK_DATA) {
      return new Promise((resolve) => setTimeout(() => resolve(MOCK_SCHEDULE), 400));
    }
    const response = await apiClient.get<ScheduleEntry[]>(`/schedules/student/?semester=${semester}&section=${section}`);
    return response.data;
  },

  getFacultySchedule: async (): Promise<ScheduleEntry[]> => {
    if (USE_MOCK_DATA) {
      return new Promise((resolve) => setTimeout(() => resolve(MOCK_SCHEDULE), 400));
    }
    const response = await apiClient.get<ScheduleEntry[]>(`/schedules/faculty/`);
    return response.data;
  },
};