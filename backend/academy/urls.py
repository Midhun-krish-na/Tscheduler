# backend/academy/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DepartmentViewSet, ClassroomViewSet, CourseViewSet

# Create a router and register our ViewSets with it
router = DefaultRouter()
router.register(r'departments', DepartmentViewSet, basename='department')
router.register(r'classrooms', ClassroomViewSet, basename='classroom')
router.register(r'courses', CourseViewSet, basename='course')

# The API URLs are now determined automatically by the router
urlpatterns = [
    path('', include(router.urls)),
]