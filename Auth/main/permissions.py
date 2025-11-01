from rest_framework import permissions

class IsSellerOrAdmin(permissions.BasePermission):
    """Allow sellers or admins to edit/delete; customers only read"""

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        if request.user.is_authenticated:
            return request.user.role in ['seller', 'admin']
        return False

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        if request.user.role == 'admin':
            return True
        return obj.seller == request.user
