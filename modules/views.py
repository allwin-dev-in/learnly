from django.shortcuts import render,get_object_or_404

from rest_framework import authentication,permissions
from rest_framework.views import APIView
from rest_framework.generics import CreateAPIView,UpdateAPIView
from rest_framework.response import Response

from modules.models import Modules
from modules.serializers import ModulesSerializer

from courses.models import Courses


from courses.permission import IsTrainer

# Create your views here.

class ModuleCreateView(APIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated,IsTrainer]
        
    def post(self,request):

        serializer_instance=ModulesSerializer(data=request.data)

        if serializer_instance.is_valid():

            cleaned_data=serializer_instance.validated_data

            course_id=cleaned_data.get("course")

            course_object=get_object_or_404(Courses,id=course_id)

            if course_object:

                last_module_object=Modules.objects.filter(course=course_id).last()

                module_num=1

                if last_module_object:
                    module_num=last_module_object.course + 1

                qs=serializer_instance.save(module_number=module_num,created_by=request.user)
                ser_inst=ModulesSerializer(qs)
                return Response(ser_inst.data)
        else:
            return Response(serializer_instance.errors)
