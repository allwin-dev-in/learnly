from rest_framework import serializers

from courses.models import Courses

class CoursesSerializer(serializers.ModelSerializer):
    class Meta:
        model=Courses
        fields="__all__"
        read_only_fields=["id","trainer","created_by","created_at","updated_at"]


