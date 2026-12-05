from rest_framework.permissions import BasePermission

class IsStudent(BasePermission):
    def has_permission(self, request, view):
        user=request.user
        if user.role=="Student":
            return True
        else:
            return False   

class IsStudentOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return request.user==obj.student

        