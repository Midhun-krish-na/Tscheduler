# backend/scheduler/serializers.py
from rest_framework import serializers
from .models import TimeSlot, WeeklySchedule, FacultyPreference
from academy.serializers import CourseSerializer, ClassroomSerializer, UserMinimalSerializer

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
    # Detailed read-only representations for GET requests
    course_details = CourseSerializer(source='course', read_only=True)
    classroom_details = ClassroomSerializer(source='classroom', read_only=True)
    timeslot_details = TimeSlotSerializer(source='timeslot', read_only=True)
    instructor_details = UserMinimalSerializer(source='instructor', read_only=True)

    class Meta:
        model = WeeklySchedule
        fields = [
            'id', 
            'course', 'course_details',
            'classroom', 'classroom_details',
            'timeslot', 'timeslot_details',
            'instructor', 'instructor_details'
        ]
        # Write-only fields expect ID integers during POST/PUT operations
        extra_kwargs = {
            'course': {'write_only': True},
            'classroom': {'write_only': True},
            'timeslot': {'write_only': True},
            'instructor': {'write_only': True},
        }

    def validate(self, attrs):
        """
        Intercepts the incoming payload to run our model validation logic
        (double-booking checks) before writing to the database.
        """
        # Create an unsaved model instance to run its full clean checks
        instance = WeeklySchedule(**attrs)
        try:
            instance.clean()
        except serializers.ValidationError as e:
            raise e
        except Exception as e:
            raise serializers.ValidationError(detail=str(e))
            
        return attrs