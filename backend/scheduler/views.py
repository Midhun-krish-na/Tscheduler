# backend/scheduler/views.py
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import TimeSlot, WeeklySchedule
from .serializers import TimeSlotSerializer, WeeklyScheduleSerializer

class TimeSlotViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows academic TimeSlots to be managed.
    """
    queryset = TimeSlot.objects.all()
    serializer_class = TimeSlotSerializer
    permission_classes = [IsAuthenticated]


class WeeklyScheduleViewSet(viewsets.ModelViewSet):
    """
    API endpoint to manage and view the master weekly timetable.
    """
    queryset = WeeklySchedule.objects.all()
    serializer_class = WeeklyScheduleSerializer
    permission_classes = [IsAuthenticated]