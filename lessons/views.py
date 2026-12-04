from django.shortcuts import render,get_object_or_404

from rest_framework.generics import CreateAPIView,UpdateAPIView
from rest_framework import authentication,permissions

from lessons.permission import IsCourseOwner 
from lessons.models import Lesson
from lessons.serializers import LessonSerializer

from modules.models import Modules

# Create your views here.

class LessonCreateView(CreateAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated,IsCourseOwner]

    serializer_class=LessonSerializer
    queryset=Lesson.objects.all()


    def perform_create(self, serializer):
        user=self.request.user
        form_data=self.request.data
        module_id=form_data.get("module")
        module_object=get_object_or_404(Modules,id=module_id)
        self.check_object_permissions(self.request,module_object)
        if module_object:
            serializer.save(created_by=user,module=module_object)


class LessonUpdateView(UpdateAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated,IsCourseOwner]

    serializer_class=LessonSerializer
    queryset=Lesson.objects.all()

    def perform_save(self,serializer):

        instance=get_object_or_404(Lesson,id=self.pk)

        form_data=self.request.data

        module_id=form_data.get("module")
        module_object=get_object_or_404(Modules,id=module_id)
        self.check_object_permissions(self.request,module_object)
        if module_object:
            serializer.save(instance=instance)