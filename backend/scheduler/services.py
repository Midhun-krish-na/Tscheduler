# backend/scheduler/services.py
from academy.models import Course, Classroom
from .models import TimeSlot, WeeklySchedule
from django.db import transaction

class TimetableGenerator:
    """
    A rule-based automated scheduling engine that generates 
    conflict-free WeeklySchedules using a constraint-satisfaction approach.
    """

    def __init__(self):
        self.errors = []

    def generate(self):
        # We use a database transaction so that if the algorithm fails halfway,
        # it rolls back completely instead of leaving a corrupted, half-built schedule.
        with transaction.atomic():
            # 1. Wipe out any existing schedule to start fresh
            WeeklySchedule.objects.all().delete()
            
            # 2. Fetch all courses that actually have an instructor assigned
            courses_to_schedule = list(Course.objects.filter(instructor__isnull=False))
            classrooms = list(Classroom.objects.all())
            timeslots = list(TimeSlot.objects.all())

            scheduled_count = 0

            # 3. Process each course "greedily"
            for course in courses_to_schedule:
                assigned = False
                instructor = course.instructor

                # Try to find a free room-timeslot combination
                for classroom in classrooms:
                    if assigned:
                        break

                    for timeslot in timeslots:
                        # Constraint Check A: Is this room already booked at this timeslot?
                        room_occupied = WeeklySchedule.objects.filter(
                            classroom=classroom, 
                            timeslot=timeslot
                        ).exists()

                        if room_occupied:
                            continue  # Room is busy, try another timeslot

                        # Constraint Check B: Is this instructor busy at this timeslot?
                        instructor_busy = WeeklySchedule.objects.filter(
                            instructor=instructor,
                            timeslot=timeslot
                        ).exists()

                        if instructor_busy:
                            continue  # Instructor is teaching elsewhere, try another timeslot

                        # If both constraints pass, lock in the booking!
                        WeeklySchedule.objects.create(
                            course=course,
                            classroom=classroom,
                            timeslot=timeslot,
                            instructor=instructor
                        )
                        assigned = True
                        scheduled_count += 1
                        break  # Break timeslot loop for this course

                if not assigned:
                    self.errors.append(f"Failed to allocate a slot for {course.code} ({course.title}) due to resource limits.")

            return {
                "success": len(self.errors) == 0,
                "scheduled_classes": scheduled_count,
                "total_courses": len(courses_to_schedule),
                "errors": self.errors
            }