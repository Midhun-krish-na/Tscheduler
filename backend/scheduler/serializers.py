# backend/scheduler/serializers.py
from rest_framework import serializers
from academy.models import Classroom, Course
from .models import TimeSlot, WeeklySchedule, FacultyPreference
from academy.serializers import CourseSerializer, ClassroomSerializer, UserMinimalSerializer
from django.contrib.auth import get_user_model

User = get_user_model()


class TimeSlotSerializer(serializers.ModelSerializer):
    class Meta:
        model = TimeSlot
        fields = ['id', 'day', 'start_time', 'end_time']


class FacultyPreferenceSerializer(serializers.ModelSerializer):
    timeslot_details = TimeSlotSerializer(source='timeslot', read_only=True)

    class Meta:
        model = FacultyPreference
        fields = ['id', 'timeslot', 'timeslot_details', 'preference_type']

    def create(self, validated_data):
        # Automatically attach the logged-in user as faculty
        user = self.context['request'].user
        preference, _ = FacultyPreference.objects.update_or_create(
            faculty=user,
            timeslot=validated_data['timeslot'],
            defaults={'preference_type': validated_data['preference_type']}
        )
        return preference


class WeeklyScheduleSerializer(serializers.ModelSerializer):
    # Nested read views for frontend rendering
    course = CourseSerializer(read_only=True)
    classroom = ClassroomSerializer(read_only=True)
    timeslot = TimeSlotSerializer(read_only=True)
    instructor = UserMinimalSerializer(read_only=True)
    substitute_instructor = UserMinimalSerializer(read_only=True)

    # Primary key write fields for manual overrides & updates
    classroom_id = serializers.PrimaryKeyRelatedField(
        queryset=Classroom.objects.all(), source='classroom', write_only=True, required=False
    )
    timeslot_id = serializers.PrimaryKeyRelatedField(
        queryset=TimeSlot.objects.all(), source='timeslot', write_only=True, required=False
    )
    instructor_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), source='instructor', write_only=True, required=False
    )
    substitute_instructor_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), source='substitute_instructor', write_only=True, required=False, allow_null=True
    )

    class Meta:
        model = WeeklySchedule
        fields = [
            'id', 
            'course', 
            'classroom', 
            'timeslot', 
            'instructor', 
            'substitute_instructor',
            'is_busy',
            'classroom_id', 
            'timeslot_id',
            'instructor_id',
            'substitute_instructor_id'
        ]

    def validate(self, attrs):
        instance = getattr(self, 'instance', None)
        
        # Determine effective values after proposed update
        target_classroom = attrs.get('classroom', instance.classroom if instance else None)
        target_timeslot = attrs.get('timeslot', instance.timeslot if instance else None)
        instructor = attrs.get('instructor', instance.instructor if instance else None)
        substitute_instructor = attrs.get('substitute_instructor', instance.substitute_instructor if instance else None)

        # Check 1: Ensure primary instructor and substitute are not the same person
        if substitute_instructor and instructor and substitute_instructor == instructor:
            raise serializers.ValidationError({
                "substitute_instructor_id": "Substitute instructor cannot be the same as the primary instructor."
            })

        if target_classroom and target_timeslot:
            # Check 2: Is classroom already booked by another class at this timeslot?
            room_conflict = WeeklySchedule.objects.filter(
                classroom=target_classroom, 
                timeslot=target_timeslot
            ).exclude(id=instance.id if instance else None).exists()

            if room_conflict:
                raise serializers.ValidationError({
                    "classroom_id": f"Classroom {target_classroom.room_number} is already occupied at this timeslot."
                })

            # Check 3: Is primary instructor already teaching another class at this timeslot?
            if instructor:
                instructor_conflict = WeeklySchedule.objects.filter(
                    instructor=instructor,
                    timeslot=target_timeslot
                ).exclude(id=instance.id if instance else None).exists()

                if instructor_conflict:
                    raise serializers.ValidationError({
                        "timeslot_id": f"Instructor {instructor.get_full_name() or instructor.username} is already assigned to another class at this timeslot."
                    })

            # Check 4: Classroom Capacity Warning/Validation
            course = instance.course if instance else attrs.get('course')
            if course and target_classroom.capacity < course.expected_students:
                raise serializers.ValidationError({
                    "classroom_id": f"Classroom capacity ({target_classroom.capacity}) is too small for expected students ({course.expected_students})."
                })

        return attrs