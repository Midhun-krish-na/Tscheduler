# backend/scheduler/services.py
from academy.models import Course, Classroom
from .models import TimeSlot, WeeklySchedule, FacultyPreference
from django.db import transaction

class TimetableGenerator:
    """
    A rule-based automated scheduling engine that generates conflict-free 
    WeeklySchedules incorporating Classroom Capacity and Faculty Availability.
    """

    def __init__(self):
        self.errors = []

    def generate(self):
        with transaction.atomic():
            WeeklySchedule.objects.all().delete()
            
            courses_to_schedule = list(Course.objects.filter(instructor__isnull=False))
            classrooms = list(Classroom.objects.all())
            timeslots = list(TimeSlot.objects.all())

            scheduled_count = 0

            for course in courses_to_schedule:
                assigned = False
                instructor = course.instructor

                # Fetch instructor preferences
                unavailable_slots = set(
                    FacultyPreference.objects.filter(
                        faculty=instructor, 
                        preference_type=FacultyPreference.PreferenceType.UNAVAILABLE
                    ).values_list('timeslot_id', flat=True)
                )

                preferred_slots = set(
                    FacultyPreference.objects.filter(
                        faculty=instructor, 
                        preference_type=FacultyPreference.PreferenceType.PREFERRED
                    ).values_list('timeslot_id', flat=True)
                )

                # Order timeslots so preferred ones are evaluated first
                sorted_timeslots = sorted(
                    timeslots, 
                    key=lambda ts: 0 if ts.id in preferred_slots else 1
                )

                # Filter classrooms by capacity (Room capacity >= Expected students)
                valid_classrooms = [c for c in classrooms if c.capacity >= course.expected_students]

                if not valid_classrooms:
                    self.errors.append(
                        f"No room large enough for {course.code} ({course.title}) - Needs capacity {course.expected_students}."
                    )
                    continue

                for classroom in valid_classrooms:
                    if assigned:
                        break

                    for timeslot in sorted_timeslots:
                        # Constraint Check 1: Faculty Unavailable Slot
                        if timeslot.id in unavailable_slots:
                            continue

                        # Constraint Check 2: Room occupied?
                        room_occupied = WeeklySchedule.objects.filter(
                            classroom=classroom, 
                            timeslot=timeslot
                        ).exists()

                        if room_occupied:
                            continue

                        # Constraint Check 3: Instructor busy?
                        instructor_busy = WeeklySchedule.objects.filter(
                            instructor=instructor,
                            timeslot=timeslot
                        ).exists()

                        if instructor_busy:
                            continue

                        # All constraints passed! Book the slot.
                        WeeklySchedule.objects.create(
                            course=course,
                            classroom=classroom,
                            timeslot=timeslot,
                            instructor=instructor
                        )
                        assigned = True
                        scheduled_count += 1
                        break

                if not assigned and course.code not in [e.split()[4] for e in self.errors if 'No room' in e]:
                    self.errors.append(
                        f"Failed to allocate slot for {course.code} ({course.title}) - Resource conflict/unavailability."
                    )

            return {
                "success": len(self.errors) == 0,
                "scheduled_classes": scheduled_count,
                "total_courses": len(courses_to_schedule),
                "errors": self.errors
            }