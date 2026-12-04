from django.shortcuts import render,get_object_or_404

from rest_framework.views import APIView
from rest_framework.generics import UpdateAPIView,RetrieveAPIView,DestroyAPIView
from rest_framework import authentication,permissions
from rest_framework.response import Response

from accounts.models import User
from accounts.serializers import UserSerializer
from accounts.models import TrainerProfile
from accounts.serializers import TrainerProfileSerializer
from accounts.models import StudentProfile
from accounts.serializers import StudentProfileSerializer

from accounts.permission import IsProfileOwner
from accounts.permission import IsUserOwner




# Create your views here.

class SignupView(APIView):
    def post(self,request):
        form_data=request.data
        serializer_instance=UserSerializer(data=form_data)
        if serializer_instance.is_valid():
            cleaned_data=serializer_instance.validated_data
            qs=User.objects.create_user(**cleaned_data)
            ser_inst=UserSerializer(qs)
            return Response(ser_inst.data)
        else:
            return Response(serializer_instance.errors)
        

    

class UserRetriveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[IsUserOwner]

    serializer_class=UserSerializer
    queryset=User.objects.all()

class TrainerProfileRetriveUpdateView(RetrieveAPIView,UpdateAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated,IsProfileOwner]

    serializer_class=TrainerProfileSerializer
    queryset=TrainerProfile.objects.all()

class StudentProfileRetriveUpdateView(RetrieveAPIView,UpdateAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated,IsProfileOwner]

    serializer_class=StudentProfileSerializer
    queryset=StudentProfile.objects.all()