from rest_framework import serializers

from courses.models import Courses

from modules.models import Modules
from modules.serializers import ModulesSerializer

class CoursesSerializer(serializers.ModelSerializer):
    modules=serializers.SerializerMethodField(read_only=True)
    class Meta:
        model=Courses
        fields="__all__"
        read_only_fields=["id","trainer","created_by","created_at","updated_at"]

    def get_modules(self,obj):
        qs=Modules.objects.filter(course=obj)
        ser_inst=ModulesSerializer(qs,many=True)
        return ser_inst.data

