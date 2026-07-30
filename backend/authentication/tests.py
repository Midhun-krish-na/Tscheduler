# backend/authentication/tests.py
from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APIClient
from academy.models import Department

User = get_user_model()

class AuthenticationTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.department = Department.objects.create(name="Computer Science", code="CS")
        self.register_url = reverse('auth_register')
        self.login_url = reverse('token_obtain_pair')

    def test_student_registration_creates_student_profile(self):
        """Verify registering a student builds a StudentProfile with department and semester."""
        payload = {
            "email": "student@tscheduler.edu",
            "username": "student_test",
            "password": "Password123!",
            "first_name": "Test",
            "last_name": "Student",
            "role": "STUDENT",
            "department_id": self.department.id,
            "semester": 3,
            "roll_number": "CS2026-001"
        }
        response = self.client.post(self.register_url, payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        user = User.objects.get(email="student@tscheduler.edu")
        self.assertEqual(user.role, User.Role.STUDENT)
        self.assertTrue(hasattr(user, 'student_profile'))
        self.assertEqual(user.student_profile.semester, 3)
        self.assertEqual(user.student_profile.department, self.department)

    def test_faculty_registration_creates_faculty_profile(self):
        """Verify registering a faculty member builds a FacultyProfile."""
        payload = {
            "email": "faculty@tscheduler.edu",
            "username": "faculty_test",
            "password": "Password123!",
            "first_name": "Test",
            "last_name": "Faculty",
            "role": "FACULTY",
            "department_id": self.department.id,
            "cabin_number": "C-101"
        }
        response = self.client.post(self.register_url, payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        user = User.objects.get(email="faculty@tscheduler.edu")
        self.assertEqual(user.role, User.Role.FACULTY)
        self.assertTrue(hasattr(user, 'faculty_profile'))
        self.assertEqual(user.faculty_profile.cabin_number, "C-101")

    def test_login_returns_user_payload_in_response(self):
        """Verify JWT login returns access token AND unencrypted user dictionary."""
        User.objects.create_user(
            email="login_user@tscheduler.edu",
            username="loginuser",
            password="Password123!",
            role="FACULTY"
        )
        payload = {
            "email": "login_user@tscheduler.edu",
            "password": "Password123!"
        }
        response = self.client.post(self.login_url, payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access", response.data)
        self.assertIn("user", response.data)
        self.assertEqual(response.data["user"]["role"], "FACULTY")