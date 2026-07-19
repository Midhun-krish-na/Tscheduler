# backend/authentication/views.py
from rest_framework_simplejwt.views import TokenObtainPairView
from .serializers import CustomTokenObtainPairSerializer

class CustomTokenObtainPairView(TokenObtainPairView):
    """
    Custom Login View that swaps out the default token layout 
    for our role-injected CustomTokenObtainPairSerializer.
    """
    serializer_class = CustomTokenObtainPairSerializer