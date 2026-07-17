# backend/scheduler/admin.py
from django.contrib import admin
from .models import TimeSlot, WeeklySchedule

@admin.register(TimeSlot)
class TimeSlotAdmin(admin.ModelAdmin):
    list_display = ('day', 'start_time', 'end_time')
    list_filter = ('day',)

@admin.register(WeeklySchedule)
class WeeklyScheduleAdmin(admin.ModelAdmin):
    list_display = ('course', 'classroom', 'instructor', 'timeslot')
    list_filter = ('timeslot__day', 'classroom')