# backend/scheduler/views.py
from rest_framework import viewsets, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import TimeSlot, WeeklySchedule
from .serializers import TimeSlotSerializer, WeeklyScheduleSerializer
from .services import TimetableGenerator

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