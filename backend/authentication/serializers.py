# backend/authentication/serializers.py
from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.db import transaction
from academy.models import Department
from .models import FacultyProfile, StudentProfile
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer


User = get_user_model()

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """(Keep your existing CustomTokenObtainPairSerializer code here)"""
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token['email'] = user.email
        token['role'] = user.role
        token['username'] = user.username
        return token

    def validate(self, attrs):
        data = super().validate(attrs)

        user_data = {
            'id': self.user.id,
            'email': self.user.email,
            'username': self.user.username,
            'first_name': self.user.first_name,
            'last_name': self.user.last_name,
            'role': self.user.role,
            'department': None,
            'semester': None,
        }

        # Inject Student Profile details if present
        if hasattr(self.user, 'student_profile') and self.user.student_profile:
            profile = self.user.student_profile
            user_data['semester'] = profile.semester
            user_data['roll_number'] = profile.roll_number
            if profile.department:
                user_data['department'] = profile.department.name

        # Inject Faculty Profile details if present
        elif hasattr(self.user, 'faculty_profile') and self.user.faculty_profile:
            profile = self.user.faculty_profile
            if profile.department:
                user_data['department'] = profile.department.name

        data['user'] = user_data
        return data

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    
    # Optional role-specific fields
    department_id = serializers.IntegerField(required=False, write_only=True, allow_null=True)
    semester = serializers.IntegerField(required=False, write_only=True, default=1)
    roll_number = serializers.CharField(required=False, write_only=True, allow_blank=True)
    cabin_number = serializers.CharField(required=False, write_only=True, allow_blank=True)

    class Meta:
        model = User
        fields = [
            'id', 'email', 'username', 'first_name', 'last_name', 
            'role', 'password', 'department_id', 'semester', 'roll_number', 'cabin_number'
        ]

    def create(self, validated_data):
        # Extract profile-specific data
        dept_id = validated_data.pop('department_id', None)
        semester = validated_data.pop('semester', 1)
        roll_number = validated_data.pop('roll_number', None)
        cabin_number = validated_data.pop('cabin_number', '')

        department = Department.objects.filter(id=dept_id).first() if dept_id else None

        # Wrap user and profile creation in an atomic transaction
        with transaction.atomic():
            user = User.objects.create_user(
                email=validated_data['email'],
                username=validated_data['username'],
                password=validated_data['password'],
                first_name=validated_data.get('first_name', ''),
                last_name=validated_data.get('last_name', ''),
                role=validated_data.get('role', 'STUDENT')
            )

            # Create the matching profile automatically based on role!
            if user.role == User.Role.STUDENT:
                StudentProfile.objects.create(
                    user=user,
                    department=department,
                    semester=semester,
                    roll_number=roll_number
                )
            elif user.role in [User.Role.FACULTY, User.Role.HOD]:
                FacultyProfile.objects.create(
                    user=user,
                    department=department,
                    cabin_number=cabin_number
                )

        return user