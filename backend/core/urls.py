# backend/core/urls.py
from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenRefreshView
from authentication.views import CustomTokenObtainPairView

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Core Authentication Endpoints
    path('api/v1/auth/login/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/v1/auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # Academic Infrastructure Endpoints
    path('api/v1/academy/', include('academy.urls')),
    
    # Scheduling Endpoints
    path('api/v1/scheduler/', include('scheduler.urls')), # Add this line
]