from django.shortcuts import render,get_object_or_404

from rest_framework.views import APIView
from rest_framework import authentication,permissions
from rest_framework.response import Response

from review.models import Review
from review.serializers import ReviewSerizliser
from review.permission import IsStudentOwnedCourse

from enrollment.models import Enrollment

# Create your views here.

class ReviewCreateView(APIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated,IsStudentOwnedCourse]

    def post(self,request):
        form_data=request.data
        serilizer_instance=ReviewSerizliser(data=form_data)


        if serilizer_instance.is_valid():
            
            enrollment_object=get_object_or_404(Enrollment,student=request.user,course=serilizer_instance.data.get("course"))

            self.check_object_permissions(request,enrollment_object)

            cleaned_data=serilizer_instance.validated_data

            qs=Review.objects.create(**cleaned_data,student=request.user)
            ser_inst=ReviewSerizliser(qs)
            return Response(ser_inst.data)
        else:
            return Response(serilizer_instance.errors)


       