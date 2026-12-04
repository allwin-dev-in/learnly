from django.shortcuts import render,get_object_or_404

from rest_framework import authentication,permissions
from rest_framework.views import APIView
from rest_framework.generics import CreateAPIView,UpdateAPIView
from rest_framework.response import Response

from modules.models import Modules
from modules.serializers import ModulesSerializer
from modules.permission import IsOwner,IsCourseOwner

from courses.models import Courses
from courses.permission import IsTrainer

# Create your views here.

class ModuleCreateView(APIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated,IsTrainer,IsCourseOwner]
        
    def post(self,request):
        form_data=request.data
        course_id=form_data.get("course")
        course_object=get_object_or_404(Courses,id=course_id)

        self.check_object_permissions(request,course_object)

        module_num=1

        if course_object:

            last_module_object=Modules.objects.filter(course=course_id).order_by("-module_number").first()

            if last_module_object:
                module_num=last_module_object.module_number + 1

            
            serializer_instance=ModulesSerializer(data=form_data)

            if serializer_instance.is_valid():
                qs=serializer_instance.save(module_number=module_num,created_by=request.user)
                ser_inst=ModulesSerializer(qs)
                return Response(ser_inst.data)
            else:
                return Response(serializer_instance.errors)


class ModuleRetriveUpdateView(APIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated,IsOwner,IsTrainer]

    def get(self,request,pk):
        qs=get_object_or_404(Modules,id=pk)
        self.check_object_permissions(request,qs)
        ser_inst=ModulesSerializer(qs)
        return Response(ser_inst.data)

    def patch(self,request,pk=None):
        form_data=request.data

        instance=get_object_or_404(Modules,id=pk)
        self.check_object_permissions(request,instance)

        serializer_instance=ModulesSerializer(data=form_data,instance=instance)
        serializer_instance.fields["course"].read_only=True
        if serializer_instance.is_valid():
            serializer_instance.save()
            return Response(serializer_instance.validated_data)
        else:
            return Response(serializer_instance.errors)
           