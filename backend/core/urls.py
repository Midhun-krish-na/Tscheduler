# backend/core/urls.py
from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenRefreshView
from authentication.views import CustomTokenObtainPairView, RegisterView

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Auth Endpoints
    path('api/v1/auth/login/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/v1/auth/register/', RegisterView.as_view(), name='auth_register'), # Add this!
    path('api/v1/auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    path('api/v1/academy/', include('academy.urls')),
    path('api/v1/scheduler/', include('scheduler.urls')),
]