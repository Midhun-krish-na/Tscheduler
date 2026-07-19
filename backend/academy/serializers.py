# backend/academy/serializers.py
from rest_framework import serializers
from .models import Department, Classroom, Course
from django.contrib.auth import get_user_model

User = get_user_model()

class UserMinimalSerializer(serializers.ModelSerializer):
    """
    Compact user serializer to display names and emails cleanly 
    inside relational representations (like who is the HOD or instructor).
    """
    class Meta:
        model = User
        fields = ['id', 'email', 'first_name', 'last_name', 'role']


class DepartmentSerializer(serializers.ModelSerializer):
    # This displays complete nested info when reading, but accepts raw ID when writing
    hod_details = UserMinimalSerializer(source='hod', read_only=True)

    class Meta:
        model = Department
        fields = ['id', 'name', 'code', 'hod', 'hod_details', 'created_at']
        extra_kwargs = {
            'hod': {'write_only': True, 'required': False}
        }


class ClassroomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Classroom
        fields = ['id', 'room_number', 'room_type', 'capacity']


class CourseSerializer(serializers.ModelSerializer):
    department_details = DepartmentSerializer(source='department', read_only=True)
    instructor_details = UserMinimalSerializer(source='instructor', read_only=True)

    class Meta:
        model = Course
        fields = [
            'id', 'department', 'department_details', 
            'code', 'title', 'credits', 
            'instructor', 'instructor_details'
        ]
        extra_kwargs = {
            'department': {'write_only': True},
            'instructor': {'write_only': True, 'required': False}
        }