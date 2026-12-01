from rest_framework import serializers

from modules.models import Modules


class ModulesSerializer(serializers.ModelSerializer):
    class Meta:
        model=Modules
        fields="__all__"
        read_only_fields=["module_number","created_by","created_at",'updated_at']

