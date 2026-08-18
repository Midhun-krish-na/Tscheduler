# backend/scheduler/services.py
from django.db import transaction
from academy.models import Course, Classroom
from .models import TimeSlot, WeeklySchedule, FacultyPreference

class CSPScheduler:
    """
    Constraint Satisfaction Problem (CSP) solver using Backtracking search 
    to construct conflict-free weekly timetables.
    """

    def __init__(self):
        self.courses = []
        self.classrooms = []
        self.timeslots = []
        self.preferences = {}  # Format: (faculty_id, timeslot_id) -> 'PREFERRED' / 'UNAVAILABLE'
        self.solution = []     # List of dicts representing valid assignments
        self.errors = []

    def load_data(self):
        # Only load courses assigned to ACTIVE faculty members
        self.courses = list(
            Course.objects.filter(
                instructor__isnull=False,
                instructor__faculty_profile__is_active_faculty=True
            ).select_related('instructor', 'instructor__faculty_profile')
        )
        self.classrooms = list(Classroom.objects.all())
        self.timeslots = list(TimeSlot.objects.all())

        # Pre-cache preferences for fast lookup O(1)
        prefs = FacultyPreference.objects.select_related('faculty', 'timeslot').all()
        for p in prefs:
            self.preferences[(p.faculty_id, p.timeslot_id)] = p.preference_type

    def is_valid_assignment(self, course, classroom, timeslot, current_assignments):
        instructor = course.instructor

        # 1. Hard Constraint: Active Faculty Check
        faculty_profile = getattr(instructor, 'faculty_profile', None)
        if faculty_profile and not faculty_profile.is_active_faculty:
            return False

        # 2. Hard Constraint: Faculty Unavailability
        pref = self.preferences.get((instructor.id, timeslot.id))
        if pref == FacultyPreference.PreferenceType.UNAVAILABLE:
            return False

        # 3. Hard Constraint: Room Capacity Check
        if classroom.capacity < course.expected_students:
            return False

        # 4. Hard Constraints: No Room or Instructor Double Booking
        for assignment in current_assignments:
            # Same classroom at the same time?
            if assignment['classroom'].id == classroom.id and assignment['timeslot'].id == timeslot.id:
                return False
            # Same instructor at the same time?
            if assignment['course'].instructor_id == instructor.id and assignment['timeslot'].id == timeslot.id:
                return False

        return True

    def score_assignment(self, course, classroom, timeslot):
        """Scores a potential valid assignment to optimize soft constraints."""
        score = 0
        
        # Soft Constraint 1: Prefer faculty preferred timeslots
        pref = self.preferences.get((course.instructor_id, timeslot.id))
        if pref == FacultyPreference.PreferenceType.PREFERRED:
            score += 10

        # Soft Constraint 2: Minimize wasted room capacity (tight room fit)
        wasted_seats = classroom.capacity - course.expected_students
        score -= (wasted_seats * 0.1)

        return score

    def backtrack(self, course_index, current_assignments):
        # Base Case: All courses successfully scheduled!
        if course_index == len(self.courses):
            self.solution = list(current_assignments)
            return True

        course = self.courses[course_index]

        # Generate all possible domain combinations for (classroom, timeslot)
        candidate_domain = []
        for classroom in self.classrooms:
            for timeslot in self.timeslots:
                if self.is_valid_assignment(course, classroom, timeslot, current_assignments):
                    score = self.score_assignment(course, classroom, timeslot)
                    candidate_domain.append((score, classroom, timeslot))

        # Sort domain choices by highest heuristic score first (Value Ordering)
        candidate_domain.sort(key=lambda x: x[0], reverse=True)

        for score, classroom, timeslot in candidate_domain:
            # Place variable choice
            assignment = {
                'course': course,
                'classroom': classroom,
                'timeslot': timeslot,
                'instructor': course.instructor
            }
            current_assignments.append(assignment)

            # Recurse to next course
            if self.backtrack(course_index + 1, current_assignments):
                return True

            # Backtrack (Unassign)
            current_assignments.pop()

        return False

    def generate(self):
        self.load_data()

        if not self.courses:
            return {
                "success": False,
                "scheduled_classes": 0,
                "errors": ["No courses with active assigned instructors were found to schedule."]
            }

        # Run the CSP Backtracking Solver
        success = self.backtrack(0, [])

        if success:
            # Atomically flush old schedules and write the optimal CSP solution
            with transaction.atomic():
                WeeklySchedule.objects.all().delete()
                schedules = [
                    WeeklySchedule(
                        course=item['course'],
                        classroom=item['classroom'],
                        timeslot=item['timeslot'],
                        instructor=item['instructor']
                    )
                    for item in self.solution
                ]
                WeeklySchedule.objects.bulk_create(schedules)

            return {
                "success": True,
                "scheduled_classes": len(self.solution),
                "total_courses": len(self.courses),
                "errors": []
            }
        else:
            return {
                "success": False,
                "scheduled_classes": 0,
                "total_courses": len(self.courses),
                "errors": ["Could not find a conflict-free schedule matching all hard constraints. Try adding more classrooms or timeslots."]
            }