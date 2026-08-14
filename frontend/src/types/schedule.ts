// frontend/src/types/schedule.ts

export interface Subject {
  id: number;
  code: string;
  name: string;
  credits: number;
  semester: number;
}

export interface Classroom {
  id: number;
  room_number: string;
  capacity: number;
  room_type: 'LECTURE' | 'LAB';
  building?: string;
}

export interface TimeSlot {
  id: number;
  day: 'MON' | 'TUE' | 'WED' | 'THU' | 'FRI' | 'SAT';
  start_time: string; // e.g., "09:00"
  end_time: string;   // e.g., "10:00"
}

export interface ScheduleEntry {
  id: number;
  subject: Subject;
  faculty_name: string;
  classroom: Classroom;
  time_slot: TimeSlot;
  semester: number;
  section: string;
}