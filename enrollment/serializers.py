from rest_framework import serializers

from enrollment.models import Enrollment

class EnrollmentSerializer(serializers.ModelSerializer):

    student=serializers.StringRelatedField(read_only=True)
    course=serializers.StringRelatedField(read_only=True)
    class Meta:
        model=Enrollment
        fields="__all__"
