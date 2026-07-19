# backend/academy/views.py
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Department, Classroom, Course
from .serializers import DepartmentSerializer, ClassroomSerializer, CourseSerializer

class DepartmentViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows Departments to be viewed or edited.
    """
    queryset = Department.objects.all().order_by('name')
    serializer_class = DepartmentSerializer
    permission_classes = [IsAuthenticated]


class ClassroomViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows Classrooms to be viewed or edited.
    """
    queryset = Classroom.objects.all().order_by('room_number')
    serializer_class = ClassroomSerializer
    permission_classes = [IsAuthenticated]


class CourseViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows Courses to be viewed or edited.
    """
    queryset = Course.objects.all().order_by('code')
    serializer_class = CourseSerializer
    permission_classes = [IsAuthenticated]