# backend/authentication/models.py
from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    class Role(models.TextChoices):
        STUDENT = 'STUDENT', 'Student'
        FACULTY = 'FACULTY', 'Faculty'
        HOD = 'HOD', 'Head of Department'

    email = models.EmailField(unique=True)
    role = models.CharField(max_length=10, choices=Role.choices, default=Role.STUDENT)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'first_name', 'last_name']

    def __str__(self):
        return f"{self.email} ({self.role})"


class FacultyProfile(models.Model):
    """Specific metadata for HODs and Faculty members."""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='faculty_profile')
    department = models.ForeignKey('academy.Department', on_delete=models.SET_NULL, null=True, blank=True)
    designation = models.CharField(max_length=100, blank=True, default='Assistant Professor')
    cabin_number = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return f"Faculty: {self.user.get_full_name()} [{self.department}]"


class StudentProfile(models.Model):
    """Specific metadata for enrolled Students."""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile')
    department = models.ForeignKey('academy.Department', on_delete=models.SET_NULL, null=True, blank=True)
    roll_number = models.CharField(max_length=30, unique=True, null=True, blank=True)
    semester = models.IntegerField(default=1)

    def __str__(self):
        return f"Student: {self.user.get_full_name()} [Sem {self.semester}]"