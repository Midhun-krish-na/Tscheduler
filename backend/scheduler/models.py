# backend/scheduler/models.py
from django.db import models
from django.core.exceptions import ValidationError
from academy.models import Classroom, Course
from django.conf import settings

class TimeSlot(models.Model):
    """
    Represents a specific day and time block in the academic week.
    """
    class DayOfWeek(models.TextChoices):
        MONDAY = 'MON', 'Monday'
        TUESDAY = 'TUE', 'Tuesday'
        WEDNESDAY = 'WED', 'Wednesday'
        THURSDAY = 'THU', 'Thursday'
        FRIDAY = 'FRI', 'Friday'
        SATURDAY = 'SAT', 'Saturday'

    day = models.CharField(max_length=3, choices=DayOfWeek.choices)
    start_time = models.TimeField()
    end_time = models.TimeField()

    class Meta:
        unique_together = ('day', 'start_time', 'end_time')
        ordering = ['day', 'start_time']

    def clean(self):
        if self.start_time >= self.end_time:
            raise ValidationError("Start time must be strictly before end time.")

    def __str__(self):
        return f"{self.get_day_display()} ({self.start_time.strftime('%I:%M %p')} - {self.end_time.strftime('%I:%M %p')})"


class FacultyPreference(models.Model):
    """Allows instructors to set preferred or unavailable timeslots."""
    class PreferenceType(models.TextChoices):
        PREFERRED = 'PREFERRED', 'Preferred'
        UNAVAILABLE = 'UNAVAILABLE', 'Unavailable'

    faculty = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='preferences')
    timeslot = models.ForeignKey(TimeSlot, on_delete=models.CASCADE)
    preference_type = models.CharField(max_length=12, choices=PreferenceType.choices, default=PreferenceType.PREFERRED)

    class Meta:
        unique_together = ('faculty', 'timeslot')

    def __str__(self):
        return f"{self.faculty.get_full_name()} - {self.timeslot} [{self.preference_type}]"
    

class WeeklySchedule(models.Model):
    """
    The master schedule model linking a course, instructor, 
    classroom, and specific timeslot.
    """
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='schedules')
    classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE, related_name='schedules')
    timeslot = models.ForeignKey(TimeSlot, on_delete=models.CASCADE, related_name='schedules')
    
    # Track which instructor is actually teaching this session
    instructor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='teaching_schedules'
    )

    class Meta:
        # Prevent assigning the exact same room to two different classes at the same time!
        unique_together = ('classroom', 'timeslot')

    def clean(self):
        # 1. Ensure the instructor isn't double-booked in another class at this same timeslot!
        overlapping_instructor = WeeklySchedule.objects.filter(
            timeslot=self.timeslot,
            instructor=self.instructor
        ).exclude(id=self.id)
        
        if overlapping_instructor.exists():
            raise ValidationError(f"Instructor {self.instructor.first_name} is already booked at this time!")

        # 2. Check if the course enrollment size matches classroom capacity (optional constraint)
        # In a full engine we would check capacity here, but we will leave this simple for now.

    def save(self, *args, **kwargs):
        self.full_clean()  # Force execution of clean() validation checks on save
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.course.code} in {self.classroom.room_number} on {self.timeslot}"