from django.shortcuts import render,get_object_or_404

from rest_framework.views import APIView
from rest_framework import authentication,permissions
from rest_framework.response import Response

from enrollment.permissions import IsStudent
from enrollment.models import Enrollment
from enrollment.serializers import EnrollmentSerializer

from courses.models import Courses

# Create your views here.

class EnrollmentCreateVIew(APIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated,IsStudent]


    def post(self,request,pk=None):

        course_id=pk
        course_object=get_object_or_404(Courses,id=course_id)

        qs=Enrollment.objects.create(student=request.user,course=course_object)
        ser_inst=EnrollmentSerializer(qs)
        return Response(ser_inst.data)
