from django.shortcuts import render

from rest_framework import authentication,permissions
from rest_framework.views import APIView
from rest_framework.generics import CreateAPIView,ListAPIView,RetrieveAPIView,UpdateAPIView
from rest_framework.views import Response

from courses.models import Courses
from courses.serializers import CoursesSerializer
from courses.permission import IsTrainer

# Create your views here.


class CourseCreateListView(APIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated,IsTrainer]

    def get(self,request):
        qs=Courses.objects.filter(id=request.user)
        serializer_instance=CoursesSerializer(qs,many=True)
        return Response(serializer_instance.data)
