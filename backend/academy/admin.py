# backend/academy/admin.py
from django.contrib import admin
from .models import Department, Classroom, Course

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'hod')

@admin.register(Classroom)
class ClassroomAdmin(admin.ModelAdmin):
    list_display = ('room_number', 'room_type', 'capacity')
    list_filter = ('room_type',)

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('code', 'title', 'department', 'instructor')
    list_filter = ('department',)
    search_fields = ('code', 'title')