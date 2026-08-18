# backend/scheduler/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    TimeSlotViewSet, 
    WeeklyScheduleViewSet, 
    FacultyPreferenceViewSet,
    GenerateTimetableView,
    MyScheduleView,
    HODStatsView,
    ExportScheduleCSVView,
    ExportSchedulePDFView,
    ScheduleGridView,
    MarkBusyAndSubstituteView  # Added for substitution workflow
)

router = DefaultRouter()
router.register(r'timeslots', TimeSlotViewSet, basename='timeslot')
router.register(r'schedules', WeeklyScheduleViewSet, basename='schedule')
router.register(r'preferences', FacultyPreferenceViewSet, basename='preference')

urlpatterns = [
    path('', include(router.urls)),
    
    # Engine Automation Trigger
    path('generate/', GenerateTimetableView.as_view(), name='generate_timetable'),
    
    # Role-Specific Dashboard API Endpoints
    path('my-schedule/', MyScheduleView.as_view(), name='my_schedule'),
    path('grid/', ScheduleGridView.as_view(), name='schedule_grid'),
    path('stats/', HODStatsView.as_view(), name='hod_stats'),

    # Teacher Busy & Substitution Action
    path('schedules/<int:pk>/mark-busy/', MarkBusyAndSubstituteView.as_view(), name='mark_busy'),

    # Export Endpoints
    path('export/csv/', ExportScheduleCSVView.as_view(), name='export_schedule_csv'),
    path('export/pdf/', ExportSchedulePDFView.as_view(), name='export_schedule_pdf'),
]