# backend/scheduler/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TimeSlotViewSet, WeeklyScheduleViewSet

router = DefaultRouter()
router.register(r'timeslots', TimeSlotViewSet, basename='timeslot')
router.register(r'schedules', WeeklyScheduleViewSet, basename='schedule')

urlpatterns = [
    path('', include(router.urls)),
]