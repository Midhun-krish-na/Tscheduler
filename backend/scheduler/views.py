# backend/scheduler/views.py
from rest_framework import viewsets, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import permissions


from .permissions import IsHODOrReadOnly
from .services import CSPScheduler
from .models import WeeklySchedule, TimeSlot, FacultyPreference
from .serializers import TimeSlotSerializer, WeeklyScheduleSerializer, FacultyPreferenceSerializer
from academy.models import Classroom, Course


import csv
from django.http import HttpResponse

from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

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
    POST endpoint allowing HOD users to trigger the CSP 
    backtracking automated timetable generation engine.
    """
    permission_classes = [IsHODOrReadOnly]

    def post(self, request):
        scheduler = CSPScheduler()
        result = scheduler.generate()

        if result["success"]:
            return Response({
                "message": "Timetable generated successfully via CSP solver!",
                "data": result
            }, status=status.HTTP_201_CREATED)
        else:
            return Response({
                "message": "Timetable generation failed due to unsatisfiable constraints.",
                "data": result
            }, status=status.HTTP_400_BAD_REQUEST)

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

class ExportScheduleCSVView(APIView):
    """
    GET endpoint allowing users to download their personalized schedule as a CSV file.
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        
        # Filter schedule based on user role
        if user.role == 'STUDENT':
            dept_id = getattr(user.student_profile, 'department_id', None) if hasattr(user, 'student_profile') else None
            schedules = WeeklySchedule.objects.filter(course__department_id=dept_id) if dept_id else WeeklySchedule.objects.all()
        elif user.role == 'FACULTY':
            schedules = WeeklySchedule.objects.filter(instructor=user)
        else:  # HOD or Admin gets full schedule
            schedules = WeeklySchedule.objects.all()

        schedules = schedules.select_related('course', 'classroom', 'timeslot', 'instructor')

        # Create HTTP response with CSV headers
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename="{user.username}_schedule.csv"'

        writer = csv.writer(response)
        writer.writerow(['Day', 'Start Time', 'End Time', 'Course Code', 'Course Title', 'Classroom', 'Instructor'])

        for item in schedules:
            writer.writerow([
                item.timeslot.get_day_display(),
                item.timeslot.start_time.strftime('%H:%M'),
                item.timeslot.end_time.strftime('%H:%M'),
                item.course.code,
                item.course.title,
                item.classroom.room_number,
                item.instructor.get_full_name() or item.instructor.username
            ])

        return response


class ExportSchedulePDFView(APIView):
    """
    GET endpoint allowing users to download a formatted PDF document of their schedule.
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        # Filter schedule based on user role
        if user.role == 'STUDENT':
            dept_id = getattr(user.student_profile, 'department_id', None) if hasattr(user, 'student_profile') else None
            schedules = WeeklySchedule.objects.filter(course__department_id=dept_id) if dept_id else WeeklySchedule.objects.all()
        elif user.role == 'FACULTY':
            schedules = WeeklySchedule.objects.filter(instructor=user)
        else:  # HOD or Admin
            schedules = WeeklySchedule.objects.all()

        schedules = schedules.select_related('course', 'classroom', 'timeslot', 'instructor')

        # Create PDF response
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="{user.username}_schedule.pdf"'

        doc = SimpleDocTemplate(response, pagesize=letter)
        elements = []
        styles = getSampleStyleSheet()

        # Title
        title_style = ParagraphStyle(
            'TitleStyle',
            parent=styles['Heading1'],
            fontSize=18,
            spaceAfter=12,
            textColor=colors.HexColor('#1E293B')
        )
        elements.append(Paragraph(f"Weekly Schedule - {user.get_full_name() or user.username}", title_style))
        elements.append(Paragraph(f"Role: {user.role}", styles['Normal']))
        elements.append(Spacer(1, 16))

        # Table Data
        data = [['Day', 'Time', 'Course', 'Room', 'Instructor']]
        for item in schedules:
            time_str = f"{item.timeslot.start_time.strftime('%H:%M')} - {item.timeslot.end_time.strftime('%H:%M')}"
            data.append([
                item.timeslot.get_day_display(),
                time_str,
                f"{item.course.code}: {item.course.title}",
                item.classroom.room_number,
                item.instructor.get_full_name() or item.instructor.username
            ])

        # PDF Table Styling
        table = Table(data, colWidths=[60, 90, 160, 60, 110])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2563EB')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
            ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#F8FAFC')),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 1), (-1, -1), 9),
        ]))

        elements.append(table)
        doc.build(elements)
        return response


class ScheduleGridView(APIView):
    """
    GET endpoint returning weekly schedule data pre-grouped in a 2D matrix
    formatted specifically for frontend calendar/grid UI components.
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        # Filter schedule based on user role
        if user.role == 'STUDENT':
            dept_id = getattr(user.student_profile, 'department_id', None) if hasattr(user, 'student_profile') else None
            schedules = WeeklySchedule.objects.filter(course__department_id=dept_id) if dept_id else WeeklySchedule.objects.all()
        elif user.role == 'FACULTY':
            schedules = WeeklySchedule.objects.filter(instructor=user)
        else:  # HOD / Admin
            schedules = WeeklySchedule.objects.all()

        schedules = schedules.select_related('course', 'classroom', 'timeslot', 'instructor')
        timeslots = TimeSlot.objects.all().order_by('start_time')

        # Distinct days present in timeslots
        days = list(dict.fromkeys([ts.day for ts in timeslots]))

        # Construct unique timeslot intervals header
        unique_intervals = []
        seen_intervals = set()
        for ts in timeslots:
            interval_key = f"{ts.start_time.strftime('%H:%M')}-{ts.end_time.strftime('%H:%M')}"
            if interval_key not in seen_intervals:
                seen_intervals.add(interval_key)
                unique_intervals.append({
                    "start_time": ts.start_time.strftime("%H:%M"),
                    "end_time": ts.end_time.strftime("%H:%M")
                })

        # Initialize empty grid: grid[DAY][TIMESLOT_ID] = None
        grid = {day: {str(ts.id): None for ts in timeslots if ts.day == day} for day in days}

        # Populate grid with scheduled classes
        for item in schedules:
            day = item.timeslot.day
            ts_id = str(item.timeslot.id)

            if day in grid and ts_id in grid[day]:
                grid[day][ts_id] = {
                    "schedule_id": item.id,
                    "course": {
                        "id": item.course.id,
                        "code": item.course.code,
                        "title": item.course.title
                    },
                    "classroom": {
                        "id": item.classroom.id,
                        "room_number": item.classroom.room_number,
                        "capacity": item.classroom.capacity
                    },
                    "instructor": {
                        "id": item.instructor.id,
                        "name": item.instructor.get_full_name() or item.instructor.username
                    }
                }

        return Response({
            "days": days,
            "intervals": unique_intervals,
            "grid": grid
        })