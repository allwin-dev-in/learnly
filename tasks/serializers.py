from rest_framework import serializers

from tasks.models import Task

class TaskSerializer(serializers.ModelSerializer):
    module=serializers.StringRelatedField(read_only=True)
    class Meta:
        model=Task
        fields="__all__"
        read_only_fields=["module","created_by","created_at","updated_at"]