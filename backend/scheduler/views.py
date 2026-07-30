# backend/scheduler/views.py
from rest_framework import viewsets, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import permissions

from .permissions import IsHODOrReadOnly
from .services import TimetableGenerator
from .models import WeeklySchedule, TimeSlot, FacultyPreference
from .serializers import TimeSlotSerializer, WeeklyScheduleSerializer, FacultyPreferenceSerializer
from academy.models import Classroom, Course


class TimeSlotViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows academic TimeSlots to be managed.
    """
    queryset = TimeSlot.objects.all()
    serializer_class = TimeSlotSerializer
    permission_classes = [IsAuthenticated]


class WeeklyScheduleViewSet(viewsets.ModelViewSet):
    """
    API endpoint allowing users to view schedules, and HODs 
    to manually override/swap classroom or timeslot allocations via PATCH.
    """
    queryset = WeeklySchedule.objects.all().select_related('course', 'classroom', 'timeslot', 'instructor')
    serializer_class = WeeklyScheduleSerializer
    permission_classes = [IsHODOrReadOnly]


class GenerateTimetableView(APIView):
    """
    POST endpoint to trigger the automated scheduling engine.
    """
    permission_classes = [IsAuthenticated]

    def post(self, request):
        generator = TimetableGenerator()
        results = generator.generate()
        
        if results["success"]:
            return Response(results, status=status.HTTP_201_CREATED)
        return Response(results, status=status.HTTP_422_UNPROCESSABLE_ENTITY)

class MyScheduleView(APIView):
    """
    GET endpoint allowing the logged-in user to fetch 
    only their assigned personal weekly classes.
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        
        # Filter schedule entries where the current user is assigned as instructor
        schedules = WeeklySchedule.objects.filter(instructor=user).select_related(
            'course', 'classroom', 'timeslot'
        )
        
        serializer = WeeklyScheduleSerializer(schedules, many=True)
        return Response({
            "user_id": user.id,
            "role": user.role,
            "total_classes": schedules.count(),
            "schedule": serializer.data
        }, status=status.HTTP_200_OK)


class HODStatsView(APIView):
    """
    GET endpoint serving aggregated metrics for HOD analytics dashboards.
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        total_classrooms = Classroom.objects.count()
        total_timeslots = TimeSlot.objects.count()
        total_courses = Course.objects.count()
        
        # Total possible booking slots in the university
        max_possible_slots = total_classrooms * total_timeslots
        
        # Actual scheduled slots
        current_schedules_count = WeeklySchedule.objects.count()
        
        # Unscheduled courses count
        scheduled_course_ids = WeeklySchedule.objects.values_list('course_id', flat=True).distinct()
        unscheduled_courses_count = Course.objects.exclude(id__in=scheduled_course_ids).count()

        # Calculate Utilization Rate Percentage
        utilization_rate = 0.0
        if max_possible_slots > 0:
            utilization_rate = round((current_schedules_count / max_possible_slots) * 100, 2)

        return Response({
            "metrics": {
                "total_courses": total_courses,
                "scheduled_courses": len(scheduled_course_ids),
                "unscheduled_courses": unscheduled_courses_count,
                "total_classrooms": total_classrooms,
                "total_timeslots": total_timeslots,
                "utilized_slots": current_schedules_count,
                "max_capacity_slots": max_possible_slots,
                "utilization_rate_percentage": utilization_rate
            }
        }, status=status.HTTP_200_OK)

class FacultyPreferenceViewSet(viewsets.ModelViewSet):
    """
    API endpoint allowing faculty to view, set, or delete 
    their timeslot preferences (PREFERRED / UNAVAILABLE).
    """
    serializer_class = FacultyPreferenceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Ensure faculty members can only view and manage their own preferences
        return FacultyPreference.objects.filter(faculty=self.request.user).select_related('timeslot')