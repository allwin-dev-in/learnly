from django.urls import path

from lessons.views import LessonCreateView
from lessons.views import LessonUpdateView

urlpatterns=[
    path("add/",LessonCreateView.as_view()),
    path("<int:pk>/",LessonUpdateView.as_view()),

]