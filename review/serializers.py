from rest_framework import serializers

from review.models import Review

class ReviewSerizliser(serializers.ModelSerializer):
    class Meta:
        model=Review
        fields="__all__"
        read_only_fields=["student","created_at","updated_at"]