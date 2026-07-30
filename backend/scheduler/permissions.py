# backend/scheduler/permissions.py
from rest_framework import permissions

class IsHODOrReadOnly(permissions.BasePermission):
    """
    Custom permission to allow read-only access for authenticated users,
    but restrict manual mutations (like PATCH/PUT/DELETE) strictly to HOD users.
    """
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        
        # Read permissions are allowed for any authenticated user
        if request.method in permissions.SAFE_METHODS:
            return True

        # Write permissions (POST, PATCH, DELETE) allowed only for HOD or Superuser
        return request.user.role == 'HOD' or request.user.is_superuser