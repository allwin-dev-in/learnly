from django.shortcuts import render,get_object_or_404

from rest_framework.views import APIView
from rest_framework import authentication,permissions
from rest_framework.response import Response

from tasks.models import Task
from tasks.serializers import TaskSerializer
from tasks.permissions import IsTrainer,IsTaskOwner

from modules.models import Modules

# Create your views here.

class TaskCreateView(APIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated,IsTrainer]

    def post(self,request):
        form_data=request.data

        module_id=form_data.get("module")
        module_object=get_object_or_404(Modules,id=module_id)
        if module_object:           
            serializer_instance=TaskSerializer(data=form_data)
            if serializer_instance.is_valid():
                cleaned_data=serializer_instance.validated_data
                qs=Task.objects.create(**cleaned_data,module=module_object,created_by=request.user)
                ser_inst=TaskSerializer(qs)
                return Response(ser_inst.data)
            else:
                return Response(serializer_instance.errors)


class TaskListView(APIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated,IsTrainer]

    def get(self,request):
        qs=Task.objects.filter(created_by=request.user)
        ser_inst=TaskSerializer(qs,many=True)
        return Response(ser_inst.data)

class TaskRetriveUpdateView(APIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated,IsTrainer,IsTaskOwner]

    def get(self,request,pk=None):
        task_object=get_object_or_404(Task,id=pk)
        self.check_object_permissions(request,task_object)

        ser_inst=TaskSerializer(task_object)
        return Response(ser_inst.data)

    def patch(self,request,pk=None):
        task_object=get_object_or_404(Task,id=pk)
        self.check_object_permissions(request,task_object)
        
        serializer_intance=TaskSerializer(task_object)
        if serializer_intance.is_valid():
            cleaned_data=serializer_intance.validated_data
            qs=Task.objects.update(**cleaned_data)
            ser_inst=TaskSerializer(qs)
            return Response (ser_inst.data)
        else:
            return Response(serializer_intance.errors)