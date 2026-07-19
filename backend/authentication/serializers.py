# backend/authentication/serializers.py
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """
    Custom JWT Serializer to inject role-based claims into the token 
    AND append user details to the unencrypted JSON response body.
    """
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        # Keep these inside the token payload for decoder stability
        token['email'] = user.email
        token['role'] = user.role
        token['username'] = user.username
        
        return token

    def validate(self, attrs):
        # 1. Run standard validation to generate the access and refresh tokens
        data = super().validate(attrs)

        # 2. Append the unencrypted user object directly to the response body
        # This matches exactly what her `response.user` code is looking for!
        data['user'] = {
            'id': self.user.id,
            'email': self.user.email,
            'username': self.user.username,
            'first_name': self.user.first_name,
            'last_name': self.user.last_name,
            'role': self.user.role,
        }

        return data