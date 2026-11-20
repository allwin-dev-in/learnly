from rest_framework import serializers

from accounts.models import User
from accounts.models import TrainerProfile
from accounts.models import StudentProfile

class UserSerializer(serializers.ModelSerializer):
    profile_details=serializers.SerializerMethodField(read_only=True)
    class Meta:
        model=User
        fields=["username","password","email","phone","role","profile_details"]

    def get_profile_details(self,obj):
        role=obj.role
        if role == "Student":
            qs=StudentProfile.objects.filter(user=obj)
            ser_inst=StudentProfileSerializer(qs,many=True)
        elif role=="Trainer":
            qs=TrainerProfile.objects.filter(user=obj)
            ser_inst=TrainerProfileSerializer(qs,many=True)
        return ser_inst.data

class TrainerProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model=TrainerProfile
        fields="__all__"
        read_only_fields=["id","user_id"]

class StudentProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model=StudentProfile
        fields="__all__"
        read_only_fields=["id","user_id"]