from rest_framework.permissions import BasePermission

class CanManageAssignments(BasePermission):
    def has_permission(self, request, view):
        # Only professors can create/update assignments
        if request.method in ["POST", "PUT", "PATCH", "DELETE"]:
            return request.user.is_authenticated and request.user.groups.filter(name="Professors").exists()
        
        # Students & Professors can view (GET requests)
        return request.user.is_authenticated
