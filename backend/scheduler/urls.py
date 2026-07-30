# backend/scheduler/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    TimeSlotViewSet, 
    WeeklyScheduleViewSet, 
    FacultyPreferenceViewSet,  # Added
    GenerateTimetableView,
    MyScheduleView,
    HODStatsView
)

router = DefaultRouter()
router.register(r'timeslots', TimeSlotViewSet, basename='timeslot')
router.register(r'schedules', WeeklyScheduleViewSet, basename='schedule')
router.register(r'preferences', FacultyPreferenceViewSet, basename='preference') # Added

urlpatterns = [
    path('', include(router.urls)),
    
    # Engine Automation Trigger
    path('generate/', GenerateTimetableView.as_view(), name='generate_timetable'),
    
    # Role-Specific Dashboard API Endpoints
    path('my-schedule/', MyScheduleView.as_view(), name='my_schedule'),
    path('stats/', HODStatsView.as_view(), name='hod_stats'),
]