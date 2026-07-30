# backend/scheduler/tests.py
from django.test import TestCase
from django.contrib.auth import get_user_model
from academy.models import Department, Classroom, Course
from scheduler.models import TimeSlot, WeeklySchedule, FacultyPreference
from scheduler.services import CSPScheduler  # <--- Updated import name

User = get_user_model()

class SchedulerEngineTests(TestCase):
    def setUp(self):
        self.department = Department.objects.create(name="Computer Science", code="CS")
        self.faculty_1 = User.objects.create_user(
            email="prof1@tscheduler.edu", username="prof1", password="Password123!", role="FACULTY"
        )
        self.faculty_2 = User.objects.create_user(
            email="prof2@tscheduler.edu", username="prof2", password="Password123!", role="FACULTY"
        )

        # Create Timeslot
        self.timeslot_mon = TimeSlot.objects.create(
            day=TimeSlot.DayOfWeek.MONDAY, start_time="09:00", end_time="10:00"
        )

        # Create Classrooms
        self.small_room = Classroom.objects.create(room_number="R101", capacity=20)
        self.large_room = Classroom.objects.create(room_number="R102", capacity=100)

    def test_timetable_generator_schedules_valid_course(self):
        """Verify generator successfully schedules a course with valid constraints."""
        Course.objects.create(
            department=self.department, code="CS101", title="Intro to CS",
            expected_students=15, instructor=self.faculty_1
        )
        generator = CSPScheduler()  # <--- Updated class reference
        results = generator.generate()

        self.assertTrue(results["success"])
        self.assertEqual(results["scheduled_classes"], 1)
        self.assertEqual(WeeklySchedule.objects.count(), 1)

    def test_capacity_constraint_rejects_small_room(self):
        """Verify course with 50 students is NOT placed in a 20-capacity classroom."""
        Course.objects.create(
            department=self.department, code="CS201", title="Data Structures",
            expected_students=50, instructor=self.faculty_1
        )
        # Delete large room so only the 20-cap small room exists
        self.large_room.delete()

        generator = CSPScheduler()  # <--- Updated class reference
        results = generator.generate()

        self.assertFalse(results["success"])
        self.assertEqual(results["scheduled_classes"], 0)

    def test_faculty_unavailability_preference_is_respected(self):
        """Verify generator skips timeslot marked as UNAVAILABLE by faculty."""
        course = Course.objects.create(
            department=self.department, code="CS301", title="Algorithms",
            expected_students=15, instructor=self.faculty_1
        )
        # Mark the only timeslot as unavailable for faculty_1
        FacultyPreference.objects.create(
            faculty=self.faculty_1, timeslot=self.timeslot_mon,
            preference_type=FacultyPreference.PreferenceType.UNAVAILABLE
        )

        generator = CSPScheduler()  # <--- Updated class reference
        results = generator.generate()

        self.assertFalse(results["success"])
        self.assertEqual(results["scheduled_classes"], 0)