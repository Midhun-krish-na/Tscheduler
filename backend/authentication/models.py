# backend/authentication/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    """
    Custom User Model to handle RBAC (Role-Based Access Control)
    for the Tscheduler platform.
    """
    class Role(models.TextChoices):
        HOD = 'HOD', 'Head of Department'
        FACULTY = 'FACULTY', 'Faculty Member'
        STUDENT = 'STUDENT', 'Student'

    # Override email to be unique and required for enterprise login
    email = models.EmailField(unique=True, blank=False, null=False)
    
    # Assign the user role
    role = models.CharField(
        max_length=10,
        choices=Role.choices,
        default=Role.STUDENT
    )
    
    # Audit tracking fields
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Use email as the primary login identifier instead of a username
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return f"{self.email} ({self.role})"