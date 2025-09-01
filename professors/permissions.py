from rest_framework.permissions import BasePermission

class IsProfessor(BasePermission):
    def has_permission(self, request, view):
        # User must be authenticated and in "Professors" group
        return request.user.is_authenticated and request.user.groups.filter(name="Professors").exists()
