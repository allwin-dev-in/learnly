from rest_framework.permissions import BasePermission

from courses.models import Courses

class IsOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return request.user==obj.created_by

class IsTrainer(BasePermission):
    def has_permission(self, request, view):
        if request.user.role=="Trainer":
            return True
        else:
            return False

