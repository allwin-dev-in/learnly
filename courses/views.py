from django.shortcuts import render,get_object_or_404

from rest_framework import authentication,permissions
from rest_framework.views import APIView
from rest_framework.generics import CreateAPIView,ListAPIView,RetrieveAPIView,UpdateAPIView
from rest_framework.views import Response

from accounts.models import TrainerProfile

from courses.models import Courses
from courses.serializers import CoursesSerializer
from courses.permission import IsOwner,IsTrainer

# Create your views here.


class CourseCreateListView(APIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated,IsTrainer]

    def get(self,request):
        qs=Courses.objects.filter(created_by=request.user)
        serializer_instance=CoursesSerializer(qs)
        return Response(serializer_instance.data)

    def post(self,request):
        user=request.user
        form_data=request.data
        serializer_instance=CoursesSerializer(data=form_data)
        if serializer_instance.is_valid():
            cleaned_data=serializer_instance.validated_data
            qs=Courses.objects.create(**cleaned_data,trainer=user,created_by=user)
            ser_inst=CoursesSerializer(qs)
            return Response(ser_inst.data)
        else:
            return Response(serializer_instance.errors)



class CourseRetriveUpdateView(RetrieveAPIView,UpdateAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated,IsOwner]

    serializer_class=CoursesSerializer
    queryset=Courses.objects.all()
