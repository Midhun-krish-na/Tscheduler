# backend/authentication/serializers.py
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """
    Custom JWT Serializer to inject role-based claims 
    directly into the unencrypted token payload.
    """
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        # Inject custom user attributes into the JWT token
        token['email'] = user.email
        token['role'] = user.role
        token['username'] = user.username
        
        return token