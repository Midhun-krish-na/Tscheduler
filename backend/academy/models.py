# backend/academy/models.py
from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError

class Department(models.Model):
    """
    Represents an academic department (e.g., Computer Science, Mechanical Eng).
    """
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=10, unique=True)  # e.g., 'CS', 'ME'
    
    # Links to the HOD (User model filtered by role)
    hod = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='managed_department',
        limit_choices_to={'role': 'HOD'}
    )
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.code})"


class Classroom(models.Model):
    """
    Represents a physical room where classes are conducted.
    """
    class RoomType(models.TextChoices):
        THEORY = 'THEORY', 'Lecture Hall / Theory Room'
        LAB = 'LAB', 'Practical Laboratory'
        SEMINAR = 'SEMINAR', 'Seminar Hall'

    room_number = models.CharField(max_length=20, unique=True)  # e.g., 'Lab 3', 'Room 402'
    room_type = models.CharField(max_length=10, choices=RoomType.choices, default=RoomType.THEORY)
    capacity = models.PositiveIntegerField(help_text="Maximum number of student seats available.")
    
    def clean(self):
        if self.capacity == 0:
            raise ValidationError("Classroom capacity must be greater than zero.")

    def __str__(self):
        return f"{self.room_number} [{self.room_type}] (Cap: {self.capacity})"


class Course(models.Model):
    """
    Represents an academic subject taught within a department.
    """
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='courses')
    code = models.CharField(max_length=20, unique=True)  # e.g., 'CS301'
    title = models.CharField(max_length=150)
    credits = models.PositiveIntegerField(default=3)
    expected_students = models.PositiveIntegerField(default=30)  # NEW: Added student count check
    
    # Primary Faculty instructor assigned to this course
    instructor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigned_courses',
        limit_choices_to={'role': 'FACULTY'}
    )

    def __str__(self):
        return f"{self.code} - {self.title}"