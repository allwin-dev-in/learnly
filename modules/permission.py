from rest_framework.permissions import BasePermission

from courses.models import Courses

# class IsCourseOwner(BasePermission):
#     def has_permission(self, request, view):
#         course_id=request.user.course
#         course_object=Courses.objects.get(id=course_id)
#         course_user=course_object.get("created_by")
#         print(course_object)
#         if course_user==request.user:
#             return True
#         else:
#             False