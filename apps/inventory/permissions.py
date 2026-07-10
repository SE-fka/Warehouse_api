from rest_framework import permissions

class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Custom permission to only allow admins to edit objects.
    Staff and authenticated users can view.
    """
    
    def has_permission(self, request, view):
        # Check if this is a Swagger schema generation request
        if getattr(view, 'swagger_fake_view', False):
            return True
        
        # Allow read-only for any authenticated user
        if request.method in permissions.SAFE_METHODS:
            return request.user and request.user.is_authenticated
        
        # Write permissions only for admins
        return request.user and request.user.is_authenticated and request.user.is_admin
    
    def has_object_permission(self, request, view, obj):
        # Check if this is a Swagger schema generation request
        if getattr(view, 'swagger_fake_view', False):
            return True
        
        # Read permissions for any authenticated user
        if request.method in permissions.SAFE_METHODS:
            return request.user and request.user.is_authenticated
        
        # Write permissions only for admins
        return request.user and request.user.is_authenticated and request.user.is_admin